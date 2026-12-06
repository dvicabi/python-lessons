"""GitHub-native entry point: data-only inputs, scoped commits, no shell evaluation."""
from __future__ import annotations

import argparse
import base64
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote


MODULE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = MODULE_ROOT.parent
OUTPUT_ROOT = Path("25_python_exam_generator/materials/generated")
RESULT_NAME = "python-exams-workflow-result.json"


class WorkflowError(ValueError):
    pass


def _integer(value, name, low, high):
    if isinstance(value, bool) or not re.fullmatch(r"[0-9]+", str(value)):
        raise WorkflowError(f"{name}: נדרש מספר שלם")
    result = int(value)
    if not low <= result <= high:
        raise WorkflowError(f"{name}: הערך חייב להיות בין {low} ל־{high}")
    return result


def generation_command(event_name, event, run_id, profiles):
    """Return argv; workflow input strings are never interpolated into a shell."""
    if not re.fullmatch(r"[0-9]+", str(run_id)):
        raise WorkflowError("מזהה ההרצה אינו תקין")
    command = [sys.executable, "-m", "examgen.repository"]
    if event_name == "push":
        return command + ["process-requests"]
    if event_name != "workflow_dispatch":
        raise WorkflowError("היצירה מותרת דרך טופס Actions או קובץ בקשה ב־main")
    inputs = event.get("inputs", {})
    if not isinstance(inputs, dict):
        raise WorkflowError("קלט ההרצה אינו תקין")
    profile = inputs.get("profile", "all")
    if not isinstance(profile, str) or profile not in {"all", *profiles}:
        raise WorkflowError("מסלול הלימוד אינו קיים")
    provider = inputs.get("provider", "local")
    if isinstance(provider, str):
        provider = {"וריאציות ממשפחות כתובות": "local",
                    "כתיבת שאלות חדשות באמצעות מודל": "openai"}.get(provider, provider)
    if not isinstance(provider, str) or provider not in {"local", "openai"}:
        raise WorkflowError("דרך היצירה אינה מוכרת")
    count = _integer(inputs.get("count", 0), "count", 0, 20)
    minutes = _integer(inputs.get("minutes", 0), "minutes", 0, 360)
    if 0 < minutes < 5:
        raise WorkflowError("משך המבחן חייב להיות לפחות 5 דקות, או 0 לברירת המחדל")
    variants = _integer(inputs.get("variants", 1), "variants", 1, 2)
    difficulty = inputs.get("difficulty", "1-5")
    match = re.fullmatch(r"\s*([1-5])\s*-\s*([1-5])\s*", str(difficulty))
    if not match or int(match[1]) > int(match[2]):
        raise WorkflowError("טווח הקושי חייב להיות למשל 1-5 או 2-4")
    topics = inputs.get("topics", "") or ""
    seed = inputs.get("seed", "") or f"github-{run_id}"
    if not isinstance(topics, str) or len(topics) > 1000 or "\x00" in topics:
        raise WorkflowError("רשימת נושאי היעד אינה תקינה")
    if not isinstance(seed, str) or len(seed) > 100 or "\x00" in seed:
        raise WorkflowError("הזרע חייב להכיל עד 100 תווים")
    if profile == "all" and topics.strip():
        raise WorkflowError("בחירת נושאי יעד ידנית אפשרית במסלול יחיד; השאירו שדה זה ריק עבור all")
    command += [
        "generate", "--profile", profile, "--provider", provider,
        "--count", str(count), "--minutes", str(minutes),
        "--variants", str(variants), "--difficulty-min", match[1],
        "--difficulty-max", match[2], f"--seed={seed}",
        "--request-id", f"github-{run_id}", "--output", "materials/generated",
    ]
    if topics.strip():
        command += [f"--topics={topics}"]
    return command


def _run_git(repo_root, args, *, env=None, check=True):
    result = subprocess.run(["git", *args], cwd=repo_root, env=env,
                            capture_output=True, text=True, check=False)
    if check and result.returncode:
        # Never report command environments or authentication values.
        raise WorkflowError(f"פעולת git נכשלה: {args[0]}. {result.stderr.strip()}")
    return result


def _staged_paths(repo_root):
    output = _run_git(repo_root, ["diff", "--cached", "--name-only", "-z"]).stdout
    return [Path(name) for name in output.split("\x00") if name]


def _scoped(paths):
    return all(path != OUTPUT_ROOT and OUTPUT_ROOT in path.parents for path in paths)


def publish_generated(repo_root, run_id, *, git_env=None):
    """Commit only generated materials, preserving concurrent remote edits.

    An index conflict is deliberately left as a failed run, never resolved by
    discarding someone else's change. Re-running reads the current main branch.
    """
    repo_root = Path(repo_root)
    if _staged_paths(repo_root):
        raise WorkflowError("קיימים שינויים מוכנים לשמירה מחוץ לפעולת הפרסום")
    output = repo_root / OUTPUT_ROOT
    if not output.exists():
        return {"changed": False, "commit": None, "files": []}
    output_parents = [repo_root.joinpath(*OUTPUT_ROOT.parts[:i]) for i in range(1, len(OUTPUT_ROOT.parts) + 1)]
    if any(path.is_symlink() for path in output_parents) or any(path.is_symlink() for path in output.rglob("*")):
        raise WorkflowError("תיקיית התוצרים אינה יכולה לכלול קישורים סמליים")
    _run_git(repo_root, ["add", "--", OUTPUT_ROOT.as_posix()])
    paths = _staged_paths(repo_root)
    if not _scoped(paths):
        raise WorkflowError("הפרסום נעצר: שינויים מחוץ לתיקיית התוצרים")
    deleted = _run_git(repo_root, ["diff", "--cached", "--diff-filter=D", "--name-only"]).stdout
    if deleted.strip():
        raise WorkflowError("הפרסום נעצר: יצירת מבחן אינה רשאית למחוק תוצרים קודמים")
    if not paths:
        return {"changed": False, "commit": None, "files": []}
    _run_git(repo_root, [
        "-c", "user.name=github-actions[bot]",
        "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
        "commit", "-m", f"Create Python assessments from GitHub run {run_id}",
    ])
    for attempt in range(3):
        _run_git(repo_root, ["fetch", "origin", "main"], env=git_env)
        rebased = _run_git(repo_root, ["rebase", "origin/main"], env=git_env, check=False)
        if rebased.returncode:
            _run_git(repo_root, ["rebase", "--abort"], env=git_env, check=False)
            raise WorkflowError("התוצרים השתנו ב־main במהלך ההרצה. לא נדרס תוכן; הריצו שוב על הגרסה העדכנית")
        pushed = _run_git(repo_root, ["push", "origin", "HEAD:refs/heads/main"], env=git_env, check=False)
        if pushed.returncode == 0:
            commit = _run_git(repo_root, ["rev-parse", "HEAD"]).stdout.strip()
            return {"changed": True, "commit": commit, "files": [p.as_posix() for p in paths]}
        if attempt == 2:
            raise WorkflowError("השמירה ב־GitHub נכשלה לאחר שלושה ניסיונות. לא בוצעה דחיפה כפויה. " + pushed.stderr.strip())
    raise AssertionError("unreachable")


def authenticated_git_environment(token, base_environment=None):
    if not token:
        raise WorkflowError("חסר אסימון ההרצה של GitHub לשמירת התוצרים")
    environment = dict(os.environ if base_environment is None else base_environment)
    # Credentials go only to git's environment; they are never written to .git/config.
    for key in list(environment):
        if key.startswith(("GIT_CONFIG_", "GIT_TRACE")) or key in {"GH_TOKEN", "GITHUB_TOKEN", "OPENAI_API_KEY", "GIT_CURL_VERBOSE"}:
            environment.pop(key)
    authorization = base64.b64encode(f"x-access-token:{token}".encode()).decode()
    environment.update({
        "GIT_CONFIG_COUNT": "1",
        "GIT_CONFIG_KEY_0": "http.https://github.com/.extraheader",
        "GIT_CONFIG_VALUE_0": f"AUTHORIZATION: basic {authorization}",
        "GIT_TERMINAL_PROMPT": "0",
        "GIT_EDITOR": "true",
        "GIT_COMMITTER_NAME": "github-actions[bot]",
        "GIT_COMMITTER_EMAIL": "41898282+github-actions[bot]@users.noreply.github.com",
    })
    return environment


def summary_text(result, repository, output_exists):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise WorkflowError("שם המאגר אינו תקין")
    if result["changed"]:
        lines = ["## המבחנים נוצרו ונשמרו בתוך GitHub", "",
                 f"נשמרו {len(result['files'])} קבצים.", "",
                 f"[הצגת השינוי](https://github.com/{repository}/commit/{result['commit']})"]
    else:
        lines = ["## אין בקשות חדשות לשמירה", "", "תוצרים שכבר נשמרו לא נוצרו שוב."]
    if output_exists:
        path = quote((OUTPUT_ROOT / "README.md").as_posix(), safe="/")
        lines += ["", f"[פתיחת אינדקס המבחנים והפתרונות](https://github.com/{repository}/blob/main/{path})"]
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description="Generate and publish Python materials inside GitHub")
    parser.add_argument("command", choices=["generate", "publish"])
    args = parser.parse_args(argv)
    try:
        if os.environ.get("GITHUB_REF") != "refs/heads/main":
            raise WorkflowError("הפקה ושמירה מתבצעות מ־main בלבד")
        run_id = os.environ.get("GITHUB_RUN_ID", "")
        if not re.fullmatch(r"[0-9]+", run_id):
            raise WorkflowError("מזהה הרצת GitHub חסר או פגום")
        if args.command == "generate":
            event_path = Path(os.environ["GITHUB_EVENT_PATH"])
            event = json.loads(event_path.read_text(encoding="utf-8"))
            if not isinstance(event, dict):
                raise WorkflowError("אירוע GitHub אינו תקין")
            curriculum = json.loads((MODULE_ROOT / "curriculum.json").read_text(encoding="utf-8"))
            profiles = [p["id"] for p in curriculum["profiles"]]
            command = generation_command(os.environ.get("GITHUB_EVENT_NAME", ""), event, run_id, profiles)
            generated = subprocess.run(command, cwd=MODULE_ROOT, capture_output=True, text=True, check=False)
            if generated.returncode:
                print(generated.stderr.strip() or "יצירת המבחנים נכשלה", file=sys.stderr)
                return generated.returncode
            result = json.loads(generated.stdout)
            if not isinstance(result, dict):
                raise WorkflowError("המחולל לא החזיר תיעוד תקין של התוצרים")
            result_path = Path(os.environ["RUNNER_TEMP"]) / RESULT_NAME
            result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
            print("היצירה הושלמה; השלב הבא שומר את התוצרים בקבצי המאגר.")
        else:
            repository = os.environ.get("GITHUB_REPOSITORY", "")
            if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
                raise WorkflowError("שם המאגר אינו תקין")
            origin = _run_git(REPO_ROOT, ["remote", "get-url", "origin"]).stdout.strip()
            if origin not in {f"https://github.com/{repository}", f"https://github.com/{repository}.git"}:
                raise WorkflowError("כתובת השמירה אינה תואמת למאגר GitHub של ההרצה")
            git_environment = authenticated_git_environment(os.environ.get("GH_TOKEN", ""))
            result = publish_generated(REPO_ROOT, run_id, git_env=git_environment)
            summary = summary_text(result, repository, (REPO_ROOT / OUTPUT_ROOT / "README.md").is_file())
            with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as file:
                file.write(summary)
            print("התוצרים נשמרו ב־GitHub." if result["changed"] else "אין תוצרים חדשים לשמירה.")
        return 0
    except (WorkflowError, OSError, ValueError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
