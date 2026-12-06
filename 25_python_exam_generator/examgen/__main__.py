import argparse
import json
from pathlib import Path
import sys

from .config import GenerationError
from .curriculum import KINDS, load_curriculum
from .engine import build_exam, family_metadata, prepare_authoring_request
from .export import export_bytes
from .providers import provider_status
from .store import ExamStore


def parser():
    p = argparse.ArgumentParser(description="מחולל מבחני Python לפי חומר שנלמד")
    sub = p.add_subparsers(dest="command", required=True)
    server = sub.add_parser("serve", help="Open the local instructor web workspace")
    server.add_argument("--port", type=int, default=8765)
    sub.add_parser("catalog", help="Print profiles, topics, families, and provider readiness")
    generate = sub.add_parser("generate", help="Generate an assessment and separate teacher/student exports")
    generate.add_argument("--config", type=Path)
    generate.add_argument("--profile")
    generate.add_argument("--topics", help="Comma-separated target topic IDs")
    generate.add_argument("--kinds", help="Comma-separated allowed question kinds")
    generate.add_argument("--provider", choices=["local", "openai"])
    generate.add_argument("--count", type=int)
    generate.add_argument("--minutes", type=int)
    generate.add_argument("--seed")
    generate.add_argument("--variants", type=int, choices=[1, 2])
    generate.add_argument("--allow-repeats", action="store_true")
    generate.add_argument("--output", type=Path, default=Path("generated_exams"))
    generate.add_argument("--no-history", action="store_true", help="Do not read or write local history")
    export = sub.add_parser("export", help="Export an already saved assessment")
    export.add_argument("id")
    export.add_argument("--format", choices=["html", "md", "json", "zip"], default="html")
    export.add_argument("--audience", choices=["student", "teacher"], default="student")
    export.add_argument("--variant", choices=["A", "B"], default="A")
    export.add_argument("--output", type=Path, required=True)
    prompt = sub.add_parser("prompt", help="Export an original-authoring brief for use in a chat without an API key")
    prompt.add_argument("--config", type=Path, required=True)
    prompt.add_argument("--output", type=Path, default=Path("generated_exams/authoring.txt"))
    imported = sub.add_parser("import", help="Validate and archive new externally authored questions; never executes their code")
    imported.add_argument("--request", type=Path, required=True)
    imported.add_argument("--questions", type=Path, required=True)
    imported.add_argument("--output", type=Path, default=Path("generated_exams"))
    return p


def write_package(exam, output):
    destination = output / exam["id"]
    destination.mkdir(parents=True, exist_ok=False)
    for audience in ["student", "teacher"]:
        for variant in exam["variants"]:
            for fmt in ["html", "md", "json"]:
                data, _ = export_bytes(exam, fmt, audience, variant["label"])
                (destination / f"{audience}_{variant['label']}.{fmt}").write_bytes(data)
        (destination / f"{audience}.zip").write_bytes(export_bytes(exam, "zip", audience)[0])
    return destination


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        if args.command == "serve":
            from .server import serve
            serve(port=args.port)
        elif args.command == "catalog":
            print(json.dumps({"curriculum": load_curriculum(), "families": family_metadata(),
                              "kinds": KINDS, "providers": provider_status()}, ensure_ascii=False, indent=2))
        elif args.command == "generate":
            config = json.loads(args.config.read_text(encoding="utf-8")) if args.config else {}
            if not isinstance(config, dict):
                raise GenerationError("קובץ ההגדרות חייב להכיל אובייקט")
            for source, dest in [("profile", "profile"), ("provider", "provider"), ("count", "question_count"),
                                 ("minutes", "duration_minutes"), ("seed", "seed"), ("variants", "variants")]:
                if getattr(args, source) is not None:
                    config[dest] = getattr(args, source)
            for field in ["topics", "kinds"]:
                if getattr(args, field):
                    config[field] = [s.strip() for s in getattr(args, field).split(",") if s.strip()]
            if args.allow_repeats:
                config["avoid_history"] = False
            store = None if args.no_history else ExamStore()
            exam = build_exam(config, store.prior_questions() if store else [])
            destination = write_package(exam, args.output)
            if store:
                store.save(exam)
            print(json.dumps({"id": exam["id"], "output": str(destination.resolve()), "warnings": exam["warnings"]}, ensure_ascii=False, indent=2))
        elif args.command == "export":
            exam = ExamStore().get(args.id)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_bytes(export_bytes(exam, args.format, args.audience, args.variant)[0])
            print(args.output.resolve())
        elif args.command == "prompt":
            brief = prepare_authoring_request(json.loads(args.config.read_text(encoding="utf-8")))
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(brief["text"], encoding="utf-8")
            args.output.with_suffix(".request.json").write_text(json.dumps(brief["request"], ensure_ascii=False, indent=2), encoding="utf-8")
            print(args.output.resolve())
        elif args.command == "import":
            brief = json.loads(args.request.read_text(encoding="utf-8"))
            data = json.loads(args.questions.read_text(encoding="utf-8"))
            if not isinstance(brief, dict) or not isinstance(brief.get("config"), dict) or not isinstance(data, dict):
                raise GenerationError("קובץ הבקשה או השאלות אינו תקין")
            store = ExamStore()
            exam = build_exam({**brief["config"], "provider": "import"}, store.prior_questions(), supplied_variants=data.get("variants"))
            destination = write_package(exam, args.output)
            store.save(exam)
            print(json.dumps({"id": exam["id"], "output": str(destination.resolve()), "warnings": exam["warnings"]}, ensure_ascii=False, indent=2))
        return 0
    except (GenerationError, ValueError, OSError, KeyError) as exc:
        print(str(exc), file=sys.stderr)
        if getattr(exc, "details", None):
            print(json.dumps(exc.details, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
