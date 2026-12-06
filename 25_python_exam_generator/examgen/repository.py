"""Publish assessments as ordinary, reviewable files in this repository.

The GitHub workflow invokes this module without running a web server or using a
local database. Hand-authored source files are trusted repository source, just
like catalog.py. Imported/model output is never executed by this module.
"""
import argparse
import copy
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from zoneinfo import ZoneInfo

from .config import GenerationError, normalize_config
from .curriculum import KINDS, ROOT, load_curriculum
from .engine import _question_points, allocate_points, build_exam
from .export import export_markdown
from .validation import fingerprint, validate_question, verify_trusted_question

SAFE_ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,79}\Z")
STATUS_LABELS = {
    "passed": "הפתרון והבדיקות הורצו בהצלחה",
    "static_only": "נבדקו מבנה, תחביר ומגבלות; הקוד לא הורץ",
    "manual_review": "תשובה עיונית; הערכה לפי המחוון",
    "dependency_missing": "חסרה ספרייה להרצת הבדיקות",
}
REQUEST_FIELDS = {"id", "profile", "provider", "count", "minutes", "variants",
                  "difficulty_min", "difficulty_max", "topics", "seed"}


def _json(value):
    return json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def _digest(value):
    return hashlib.sha256(_json(value).encode()).hexdigest()


def _load(path):
    if path.is_symlink() or path.stat().st_size > 4_000_000:
        raise GenerationError(f"קובץ מקור אינו תקין: {path.name}")
    return json.loads(path.read_text(encoding="utf-8"))


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _profile_map():
    return {p["id"]: p for p in load_curriculum()["profiles"]}


def _source_commit():
    result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                            capture_output=True, text=True, check=False)
    return result.stdout.strip() if result.returncode == 0 else None


def _table_text(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def practice_markdown(exam, label):
    variant = next(v for v in exam["variants"] if v["label"] == label)
    lines = ['<div dir="rtl">', "", f"# מדריך תרגול: {exam['title']}", "",
             f"[פתיחת השאלות](student_{label}.md) · [פתרונות מלאים ומחוון](teacher_{label}.md)", "",
             "נסו תחילה לפתור באופן עצמאי. פתחו רמז אחד בכל פעם, ותעדו מה השתנה בדרך הפתרון שלכם.", "",
             "בשאלות מעקב בונים טבלה עצמאית על נייר לפני הרצת הקוד.", ""]
    for i, q in enumerate(variant["questions"], 1):
        lines.extend([f"## שאלה {i}: {q['title']}", ""])
        for number, hint in enumerate(q["hints"], 1):
            lines.extend(["<details>", f"<summary>רמז {number}</summary>", "", hint, "", "</details>", ""])
        lines.extend(["### בדיקה עצמית", ""])
        lines.extend(f"- {item}" for item in q["mistakes"])
        lines.extend(["", "לאחר הפתרון, השוו למחוון ולדרך החלופית בעותק המורה. הסבירו מדוע הפתרון תקין גם במקרה קצה.", ""])
    return "\n".join(lines + ["</div>", ""])


def quality_markdown(exam):
    curriculum = load_curriculum()
    topics = {t["id"]: t["label"] for t in curriculum["topics"]}
    kinds = {k["id"]: k["label"] for k in KINDS}
    lines = ['<div dir="rtl">', "", "# מפת המבחן ובדיקות", "",
             "| גרסה | שאלה | נושא | סוג | קושי | דקות משוערות | מצב הבדיקה |",
             "| --- | --- | --- | --- | ---: | ---: | --- |"]
    for variant in exam["variants"]:
        for q in variant["questions"]:
            fields = [variant["label"], q["title"], topics[q["topic"]], kinds[q["kind"]],
                      q["difficulty"], q["estimated_minutes"],
                      STATUS_LABELS.get(q["validation"]["status"], q["validation"]["status"])]
            lines.append("| " + " | ".join(map(_table_text, fields)) + " |")
    lines.extend(["", "## חומר שנדרש לפתרון", "",
                  ", ".join(topics[t] for t in exam["config"]["learned_topics"]), "",
                  "## הערות הוראה", ""])
    lines.extend(f"- {warning}" for warning in exam["warnings"])
    lines.extend(["", "הצלחה בבדיקות מאמתת את מקרי הבדיקה שנכתבו. איכות ההסבר, זמן העבודה והתאמה לכיתה דורשים שיקול דעת של המורה.", "",
                  "פרטי המקור, ההגדרות ותוצאות הבדיקות נשמרים גם ב־[exam.json](exam.json).", "", "</div>", ""])
    return "\n".join(lines)


def _pack_files(exam):
    """No HTML app or hidden teacher fields in student files; all outputs are Git files."""
    files = {"exam.json": _json(exam), "request.json": _json(exam["config"]),
             "quality.md": quality_markdown(exam)}
    lines = ['<div dir="rtl">', "", f"# {exam['title']}", "",
             f"{exam['config']['question_count']} שאלות · {exam['config']['duration_minutes']} דקות · {exam['config']['total_points']} נקודות", "",
             "| גרסה | שאלות | פתרונות ומחוון | מדריך תרגול |", "| --- | --- | --- | --- |"]
    for v in exam["variants"]:
        label = v["label"]
        for audience in ("student", "teacher"):
            files[f"{audience}_{label}.md"] = export_markdown(exam, audience, label)
        files[f"practice_{label}.md"] = practice_markdown(exam, label)
        lines.append(f"| {label} | [נוסח תלמיד](student_{label}.md) | [עותק מורה](teacher_{label}.md) | [רמזים ובדיקה עצמית](practice_{label}.md) |")
        for i, q in enumerate(v["questions"], 1):
            if q["solution_code"]:
                files[f"solutions/{label}{i:02d}.py"] = q["solution_code"].rstrip() + "\n"
    lines.extend(["", "[מפת שאלות ובדיקות](quality.md) · [קובצי פתרון](solutions/) · [הגדרות](request.json)", "",
                  "הקבצים פתוחים לקריאה ישירות ב־GitHub. מדריך התרגול והפתרונות נפרדים מנוסח התלמיד.", "",
                  "</div>", ""])
    files["README.md"] = "\n".join(lines)
    return files


def _write_files(destination, files):
    for name, contents in files.items():
        _write(destination / name, contents)


def compile_authored(document, verification=None, *, verify=False):
    """Compile reviewed, on-disk source. This is not a general JSON upload API.

    verify=True is an explicit maintainer/CI action for code in authored/*.json.
    External generation never calls this function or this execution path.
    """
    if not isinstance(document, dict) or set(document) != {"config", "variants"}:
        raise GenerationError("מקור כתיבה חייב לכלול config ו־variants בלבד")
    config = normalize_config(document["config"])
    if config["provider"] != "import" or not document["config"].get("seed"):
        raise GenerationError("מקור כתיבה חייב לכלול provider=import וזרע קבוע")
    raw_variants = document["variants"]
    if not isinstance(raw_variants, list) or len(raw_variants) != config["variants"]:
        raise GenerationError("מספר גרסאות המקור אינו תואם להגדרות")
    source_hash = _digest(document)
    stored = verification if isinstance(verification, dict) and verification.get("source_hash") == source_hash else {}
    stored_questions = stored.get("questions", {})
    if not isinstance(stored_questions, dict):
        stored_questions = {}
    report = {"source_hash": source_hash, "questions": {}}
    variants, warnings, seen = [], [], set()
    curriculum = load_curriculum()
    for vi, raw_variant in enumerate(raw_variants):
        if not isinstance(raw_variant, dict) or set(raw_variant) != {"label", "questions"} or raw_variant["label"] != "AB"[vi]:
            raise GenerationError("מבנה גרסת מקור אינו תקין")
        raw_questions = raw_variant["questions"]
        if not isinstance(raw_questions, list) or len(raw_questions) != config["question_count"]:
            raise GenerationError("מספר שאלות המקור אינו תואם להגדרות")
        questions = copy.deepcopy(raw_questions)
        for qi, q in enumerate(questions, 1):
            key = f"{'AB'[vi]}{qi:02d}"
            errors, notices = validate_question(q, config, curriculum)
            if errors or notices:
                raise GenerationError(f"מקור {config['profile']}/{key} אינו עומד במפרט", errors + notices)
            question_hash = fingerprint(q)
            if question_hash in seen:
                raise GenerationError("שאלה זהה מופיעה פעמיים במקור הכתיבה")
            seen.add(question_hash)
            if verify:
                result = verify_trusted_question(q)
                if result["status"] not in {"passed", "manual_review"}:
                    raise GenerationError(f"בדיקת פתרון נכשלה: {config['profile']}/{key}", result["warnings"])
            elif key in stored_questions:
                result = copy.deepcopy(stored_questions[key])
                if not isinstance(result, dict) or set(result) != {"status", "checks", "warnings"} or result["status"] not in {"passed", "manual_review", "static_only"}:
                    raise GenerationError("דוח אימות המקור אינו תקין")
            else:
                result = {"status": "static_only", "checks": ["schema", "curriculum", "syntax"],
                          "warnings": ["פתרון המקור טרם הורץ בתהליך האימות"]}
            report["questions"][key] = result
            q.update({"id": key, "fingerprint": question_hash, "validation": result})
            warnings.extend(result["warnings"])
        if {q["topic"] for q in questions} != set(config["topics"]):
            raise GenerationError("מקור הכתיבה אינו מכסה בדיוק את נושאי היעד")
        minutes = sum(q["estimated_minutes"] for q in questions)
        if minutes > config["duration_minutes"]:
            raise GenerationError("משך שאלות המקור חורג ממשך המבחן")
        if vi:
            first = variants[0]["questions"]
            if any(any(q[f] != first[i][f] for f in ("topic", "kind", "difficulty")) for i, q in enumerate(questions)):
                raise GenerationError("גרסאות המקור אינן חולקות אותו תכנון")
            points = [q["points"] for q in first]
        else:
            points = _question_points([q["estimated_minutes"] for q in questions], config["total_points"])
        for q, pts in zip(questions, points):
            q["points"] = pts
            for row, value in zip(q["rubric"], allocate_points([r["weight"] for r in q["rubric"]], pts)):
                row["points"] = value
        variants.append({"label": "AB"[vi], "questions": questions, "estimated_minutes": minutes})
    warnings.append("דרגות הקושי וזמני הפתרון הם הערכות הוראה ויש להתאים אותם לכיתה")
    exam = {"schema_version": 1, "id": f"authored-{config['profile']}-{source_hash[:12]}",
            "title": config["title"], "config": config, "variants": variants,
            "warnings": list(dict.fromkeys(warnings)),
            "quality": {"review_status": "authored", "originality": "repository_authored",
                        "curriculum_version": curriculum["version"],
                        "coverage": config["topics"], "source_hash": source_hash},
            "provenance": {"kind": "repository_authored", "source": f"authored/{config['profile']}.json",
                           "source_sha256": source_hash}}
    return exam, report


def _ready_index(exams):
    profiles = _profile_map()
    lines = ['<div dir="rtl">', "", "# מבחנים מוכנים: מהתיכון ועד האקדמיה", "",
             "כל חבילה נכתבה כמבחן עצמאי, עם משימות משנה, פתרונות, מחוון ורמזים מדורגים. פותחים את הקבצים ישירות כאן.", "",
             "הסדר הוא רצף הוראה מוצע. רמת הקושי נקבעת בתוך החומר שנלמד; מסלולי הנתונים והפרויקטים הם ענפים עצמאיים.", "",
             "| מסלול | שאלות | דקות | שאלות לתלמיד | פתרונות | תרגול |", "| --- | ---: | ---: | --- | --- | --- |"]
    for exam in exams:
        pid = exam["config"]["profile"]
        lines.append(f"| [{profiles[pid]['label']}]({pid}/README.md) | {exam['config']['question_count']} | {exam['config']['duration_minutes']} | [פתיחה]({pid}/student_A.md) | [פתיחה]({pid}/teacher_A.md) | [פתיחה]({pid}/practice_A.md) |")
    lines.extend(["", "לכל חבילה מצורפים מפת נושאים, חומר מקדים, תוצאות בדיקות וקובצי Python של הפתרונות.", "",
                  "[חזרה למדריך](../../README.md) · [תוצרים נוספים מהרצות GitHub](../generated/README.md)", "", "</div>", ""])
    return "\n".join(lines)


def render_authored(*, check=False, verify=False, source_dir=None, output=None):
    source_dir = Path(source_dir or ROOT / "authored")
    output = Path(output or ROOT / "materials" / "ready")
    expected_profiles = list(_profile_map())
    actual = {p.stem for p in source_dir.glob("*.json")}
    if actual != set(expected_profiles):
        raise GenerationError("נדרשים מקורות לכל 11 המסלולים", sorted(set(expected_profiles) ^ actual))
    exams, all_files = [], {}
    for pid in expected_profiles:
        document = _load(source_dir / f"{pid}.json")
        prior_report = output / pid / "verification.json"
        report = _load(prior_report) if prior_report.exists() else None
        exam, report = compile_authored(document, report, verify=verify)
        if exam["config"]["profile"] != pid:
            raise GenerationError("שם קובץ המקור אינו תואם למסלול")
        files = _pack_files(exam)
        files["verification.json"] = _json(report)
        all_files.update({f"{pid}/{name}": contents for name, contents in files.items()})
        exams.append(exam)
    all_files["README.md"] = _ready_index(exams)
    if check:
        mismatches = [name for name, text in all_files.items()
                      if not (output / name).is_file() or (output / name).read_text(encoding="utf-8") != text]
        actual_files = {str(p.relative_to(output)) for p in output.rglob("*") if p.is_file()}
        mismatches.extend(sorted(actual_files - set(all_files)))
        if mismatches:
            raise GenerationError("התוצרים אינם תואמים למקורות. הריצו render-authored --verify", mismatches[:20])
        if any(q["validation"]["status"] == "static_only" for e in exams for v in e["variants"] for q in v["questions"]):
            raise GenerationError("חסרים דוחות הרצה מאומתים למקורות")
    else:
        # Prepare the full set before touching an existing published directory.
        output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="examgen-ready-", dir=output.parent) as tmp:
            staged = Path(tmp) / "ready"
            _write_files(staged, all_files)
            backup = Path(tmp) / "previous"
            if output.exists():
                output.rename(backup)
            try:
                staged.rename(output)
            except OSError:
                if backup.exists():
                    backup.rename(output)
                raise
    return {"profiles": len(exams), "questions": sum(len(v["questions"]) for e in exams for v in e["variants"]),
            "files": len(all_files), "path": str(output)}


def normalize_request(raw):
    if not isinstance(raw, dict) or set(raw) - REQUEST_FIELDS:
        raise GenerationError("שדות בקשת היצירה אינם תקינים")
    request = {"id": raw.get("id", ""), "profile": raw.get("profile", "all"),
               "provider": raw.get("provider", "local"), "count": raw.get("count", 0),
               "minutes": raw.get("minutes", 0), "variants": raw.get("variants", 1),
               "difficulty_min": raw.get("difficulty_min", 1), "difficulty_max": raw.get("difficulty_max", 5),
               "topics": raw.get("topics", []), "seed": raw.get("seed", "")}
    if not isinstance(request["id"], str) or not SAFE_ID.fullmatch(request["id"]):
        raise GenerationError("מזהה בקשה חייב להכיל עד 80 אותיות אנגליות קטנות, ספרות, מקף או קו תחתון")
    if not isinstance(request["profile"], str) or request["profile"] not in {"all", *_profile_map()}:
        raise GenerationError("מסלול לא מוכר")
    if request["provider"] not in ("local", "openai"):
        raise GenerationError("דרך היצירה אינה נתמכת")
    for name, lo, hi in [("count", 0, 20), ("minutes", 0, 360), ("variants", 1, 2),
                         ("difficulty_min", 1, 5), ("difficulty_max", 1, 5)]:
        if type(request[name]) is not int or not lo <= request[name] <= hi:
            raise GenerationError(f"ערך לא תקין: {name}")
    if request["minutes"] and request["minutes"] < 5:
        raise GenerationError("משך המבחן צריך להיות 5 דקות לפחות")
    if request["difficulty_min"] > request["difficulty_max"]:
        raise GenerationError("טווח הקושי הפוך")
    if not isinstance(request["topics"], list) or any(not isinstance(t, str) for t in request["topics"]):
        raise GenerationError("נושאי היעד חייבים להיות רשימה")
    request["topics"] = list(dict.fromkeys(request["topics"]))
    if request["profile"] == "all" and request["topics"]:
        raise GenerationError("בחירת נושאים מפורשת דורשת בחירת מסלול אחד")
    if not isinstance(request["seed"], str) or len(request["seed"]) > 100:
        raise GenerationError("הזרע צריך להיות טקסט באורך עד 100 תווים")
    request["seed"] = request["seed"] or request["id"]
    return request


def _prior_questions(output, profile, *, include_ready=False):
    exams = [_load(path) for path in output.glob(f"*/{profile}/exam.json")]
    exams.sort(key=lambda exam: (exam.get("created_at", ""), exam["id"]))
    exams = exams[-200:]
    if include_ready:
        exams += [_load(path) for path in sorted((ROOT / "materials" / "ready").glob("*/exam.json"))]
    questions = []
    for exam in exams:
        questions.extend(q for v in exam["variants"] for q in v["questions"])
    return questions


def _batch_index(manifest):
    lines = ['<div dir="rtl">', "", f"# יצירה {manifest['id']}", "",
             f"דרך היצירה: {manifest['method_label']}", "",
             "| מסלול | שאלות בכל גרסה | גרסאות | קבצים |", "| --- | ---: | --- | --- |"]
    for p in manifest["profiles"]:
        lines.append(f"| {p['label']} | {p['question_count']} | {', '.join(p['variants'])} | [פתיחת החבילה]({p['id']}/README.md) |")
    lines.extend(["", "[פרטי הבקשה והמקור](manifest.json) · [כל ההרצות](../README.md)", "", "</div>", ""])
    return "\n".join(lines)


def _generated_index(manifests):
    lines = ['<div dir="rtl">', "", "# תוצרים שנוצרו בתוך GitHub", "",
             "כל הרצה נשמרת בתיקייה נפרדת, עם המפרט, השאלות, הפתרונות והרמזים. הרצה חדשה אינה מוחקת מבחן קודם.", "",
             "[יצירת מבחן נוסף](https://github.com/dvicabi/python-lessons/actions/workflows/create-python-exams.yml) · [11 החבילות המקוריות](../ready/README.md)", "",
             "| הרצה | נוצרה | דרך יצירה | מסלולים |", "| --- | --- | --- | ---: |"]
    for m in sorted(manifests, key=lambda x: (x["created_at"], x["id"]), reverse=True):
        lines.append(f"| [{m['id']}]({m['id']}/README.md) | {_table_text(m['created_at'])} | {m['method_label']} | {len(m['profiles'])} |")
    return "\n".join(lines + ["", "</div>", ""])


def _existing_batch(request, output):
    destination = output / request["id"]
    signature = _digest(request)
    manifest_path = destination / "manifest.json"
    if destination.exists():
        if not manifest_path.is_file():
            raise GenerationError("תיקיית ההרצה קיימת אך חסר בה מניפסט; לא נדרסים תוצרים")
        manifest = _load(manifest_path)
        if manifest.get("id") != request["id"] or manifest.get("request_hash") != signature:
            raise GenerationError("מזהה הבקשה כבר קיים עם הגדרות אחרות; בחרו מזהה חדש")
        checksums = manifest.get("files_sha256")
        if not isinstance(checksums, dict) or not checksums:
            raise GenerationError("חסרים גיבובי הקבצים במניפסט ההרצה")
        for name, expected in checksums.items():
            relative = Path(name)
            if relative.is_absolute() or ".." in relative.parts or "\\" in name or not isinstance(expected, str) or not re.fullmatch(r"[a-f0-9]{64}", expected):
                raise GenerationError("מניפסט ההרצה מכיל נתיב או גיבוב פגום")
            target = destination / name
            if target.is_symlink() or not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest() != expected:
                raise GenerationError("תוצר שמור השתנה או חסר; הרצה חוזרת לא תדרוס אותו")
        return {"batch_id": request["id"], "path": str(destination), "files": 0, "already_exists": True}
    return None


def _request_configs(request):
    profiles = _profile_map()
    selected = list(profiles) if request["profile"] == "all" else [request["profile"]]
    if request["provider"] == "openai" and not os.environ.get("OPENAI_API_KEY"):
        raise GenerationError("יצירה חדשה באמצעות מודל דורשת Secret בשם OPENAI_API_KEY בהגדרות Actions של הריפו. הבקשה לא הומרה לווריאציה ולא נשמרו תוצרים חלקיים")
    configs = []
    for pid in selected:
        config = {"profile": pid, "provider": request["provider"],
                  "title": f"{profiles[pid]['label']} · מבחן תרגול", "variants": request["variants"],
                  "seed": f"{request['seed']}:{pid}"[:120],
                  "difficulty_min": request["difficulty_min"], "difficulty_max": request["difficulty_max"],
                  # Reusing a finite authored family is explicitly the local mode.
                  "avoid_history": request["provider"] != "local"}
        if request["count"]:
            config["question_count"] = request["count"]
        if request["minutes"]:
            config["duration_minutes"] = request["minutes"]
        if request["topics"]:
            config["topics"] = request["topics"]
        configs.append(normalize_config(config))
    return configs


def generate_repository(raw_request, *, output=None):
    request = normalize_request(raw_request)
    output = Path(output or ROOT / "materials" / "generated")
    existing = _existing_batch(request, output)
    if existing:
        return existing
    destination = output / request["id"]
    signature = _digest(request)
    configs = _request_configs(request)
    profiles = _profile_map()
    existing_manifests = [_load(p) for p in output.glob("*/manifest.json")]
    priors = {config["profile"]: _prior_questions(output, config["profile"], include_ready=request["provider"] == "openai")
              for config in configs}
    # Validate every request before the first possible paid provider call.
    all_files, exams = {}, []
    for config in configs:
        pid = config["profile"]
        prior = priors[pid]
        exam = build_exam(config, prior)
        prior_fingerprints = {q.get("fingerprint", fingerprint(q)) for q in prior}
        if any(q["fingerprint"] in prior_fingerprints for v in exam["variants"] for q in v["questions"]):
            raise GenerationError(f"נוצר נוסח זהה לשאלה שכבר נשמרה במסלול {pid}. שנו את הזרע או המפרט; לא נשמר מבחן חלקי")
        exam["provenance"] = {"kind": "github_generation", "request_id": request["id"],
                              "source_commit": _source_commit(), "run_id": os.environ.get("GITHUB_RUN_ID"),
                              "method": request["provider"]}
        all_files.update({f"{pid}/{name}": text for name, text in _pack_files(exam).items()})
        exams.append(exam)
    manifest = {"schema_version": 1, "id": request["id"], "request": request,
                "request_hash": signature, "created_at": datetime.now(ZoneInfo("Asia/Jerusalem")).isoformat(timespec="seconds"),
                "source_commit": _source_commit(), "run_id": os.environ.get("GITHUB_RUN_ID"),
                "method_label": "וריאציות ממשפחות כתובות" if request["provider"] == "local" else "כתיבת שאלות חדשות באמצעות מודל",
                "profiles": [{"id": e["config"]["profile"], "label": profiles[e["config"]["profile"]]["label"],
                              "question_count": e["config"]["question_count"], "variants": [v["label"] for v in e["variants"]]} for e in exams]}
    all_files["README.md"] = _batch_index(manifest)
    manifest["files_sha256"] = {name: hashlib.sha256(text.encode()).hexdigest() for name, text in all_files.items()}
    all_files["manifest.json"] = _json(manifest)
    index_text = _generated_index(existing_manifests + [manifest])
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="examgen-publish-", dir=output.parent) as tmp:
        staged = Path(tmp) / request["id"]
        _write_files(staged, all_files)
        staged.rename(destination)
        try:
            index_temp = Path(tmp) / "index.md"
            _write(index_temp, index_text)
            os.replace(index_temp, output / "README.md")
        except OSError:
            shutil.rmtree(destination)
            raise
    return {"batch_id": request["id"], "path": str(destination), "files": len(all_files) + 1,
            "profiles": len(exams), "already_exists": False}


def process_requests(*, request_dir=None, output=None):
    request_dir = Path(request_dir or ROOT / "requests")
    output = Path(output or ROOT / "materials" / "generated")
    requests = []
    for path in sorted(request_dir.glob("*.json")):
        request = normalize_request(_load(path))
        if request["id"] != path.stem:
            raise GenerationError("שם קובץ הבקשה חייב להיות זהה למזהה הבקשה")
        requests.append(request)
    # A malformed later request must not waste earlier paid generation.
    for request in requests:
        if not _existing_batch(request, output):
            _request_configs(request)
    results = [generate_repository(request, output=output) for request in requests]
    return {"batches": results, "files": sum(r["files"] for r in results)}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create and read assessment files entirely in GitHub")
    sub = parser.add_subparsers(dest="command", required=True)
    authored = sub.add_parser("render-authored")
    authored.add_argument("--check", action="store_true")
    authored.add_argument("--verify", action="store_true")
    generate = sub.add_parser("generate")
    generate.add_argument("--profile", default="all")
    generate.add_argument("--provider", choices=["local", "openai"], default="local")
    generate.add_argument("--count", type=int, default=0)
    generate.add_argument("--minutes", type=int, default=0)
    generate.add_argument("--variants", type=int, choices=[1, 2], default=1)
    generate.add_argument("--difficulty-min", type=int, default=1)
    generate.add_argument("--difficulty-max", type=int, default=5)
    generate.add_argument("--topics", default="")
    generate.add_argument("--seed", default="")
    generate.add_argument("--request-id", required=True)
    generate.add_argument("--output", type=Path, default=ROOT / "materials" / "generated")
    sub.add_parser("process-requests")
    args = parser.parse_args(argv)
    try:
        if args.command == "render-authored":
            result = render_authored(check=args.check, verify=args.verify)
        elif args.command == "process-requests":
            result = process_requests()
        else:
            result = generate_repository({"id": args.request_id, "profile": args.profile, "provider": args.provider,
                "count": args.count, "minutes": args.minutes, "variants": args.variants,
                "difficulty_min": args.difficulty_min, "difficulty_max": args.difficulty_max,
                "topics": [t.strip() for t in args.topics.split(",") if t.strip()], "seed": args.seed}, output=args.output)
        print(_json(result), end="")
        return 0
    except (GenerationError, ValueError, OSError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        for detail in getattr(exc, "details", []):
            print(detail, file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
