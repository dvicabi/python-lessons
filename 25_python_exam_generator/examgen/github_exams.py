"""GitHub-native assessment request handler (no local service needed).

The repository is public. Only owner requests may generate and commit content.
Never execute imported or model-generated Python. Only the trusted catalog runs.
"""
import argparse
import copy
from datetime import datetime, timezone
import hashlib
import html
import json
import os
from pathlib import Path
import random
import re
import sys
from urllib.parse import quote

from . import github_families
from .catalog import FAMILIES
from .config import GenerationError, normalize_config
from .curriculum import load_curriculum, topic_closure
from .engine import build_exam, allocate_points
from .export import public_exam, export_bytes, code_fence
from .providers import generate_model_questions
from .validation import fingerprint, validate_question, verify_trusted_question, too_similar

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "generated"
REPO = "dvicabi/python-lessons"
TRACKS = {
    "school_read": ("תיכון · קריאת קוד", "trace", "school_loops"),
    "school_write": ("תיכון · כתיבת קוד", "write", "school_loops"),
    "university_read": ("אקדמיה · קריאת קוד", "trace", "university_core"),
    "university_write": ("אקדמיה · כתיבת קוד", "write", "sample_exam"),
}
ACADEMIC_TOPICS = list(github_families.ACADEMIC)
ACADEMIC_POINTS = [20, 15, 35, 30]
ACADEMIC_MINUTES = [23, 17, 38, 35]
ACADEMIC_DIFFICULTIES = [4, 3, 4, 4]
SAFE_ID = re.compile(r"^(?:issue|run|demo)-[a-zA-Z0-9-]{1,70}$")
ALLOWED_CONFIG = {"title","profile","topics","learned_topics","difficulty_min","difficulty_max",
                  "question_count","duration_minutes","variants","blocked_constructs",
                  "max_loop_depth","avoid_history","seed","provider","context","total_points"}


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")


def normalize_request(request):
    if not isinstance(request, dict) or set(request) != {"version","track","publication","config"}:
        raise GenerationError("מבנה בקשה לא תקין")
    if request["version"] != 1 or request["track"] not in TRACKS:
        raise GenerationError("מסלול לא מוכר")
    track = request["track"]
    label, kind, default_profile = TRACKS[track]
    publication = request["publication"]
    if publication not in ("practice","student_only"):
        raise GenerationError("סוג פרסום לא תקין")
    raw = request["config"]
    if not isinstance(raw, dict) or set(raw)-ALLOWED_CONFIG:
        raise GenerationError("הגדרות לא מוכרות")
    config = dict(raw)
    profile = config.get("profile", default_profile)
    if profile == "auto":
        profile = default_profile
    academic = profile == "sample_exam"
    if academic and track != "university_write":
        raise GenerationError("מבנה המבחן האקדמי מיועד לכתיבת קוד")
    if track.startswith("school") and not profile.startswith("school_") and profile != "engineering_projects":
        raise GenerationError("יש לבחור מסלול תיכון")
    if track.startswith("university") and profile not in (
            "sample_exam","university_core","university_advanced","data_analysis","data_visualization"):
        raise GenerationError("יש לבחור מסלול אקדמי")
    config["profile"] = "university_core" if academic else profile
    config["kinds"] = [kind]  # caller cannot mix types
    config.setdefault("title", label)
    config.setdefault("total_points", 100)
    config.setdefault("avoid_history", False)
    config.setdefault("provider", "local")
    if config["provider"] not in ("local","openai"):
        raise GenerationError("ספק יצירה לא תקין")
    if academic:
        config.update(topics=ACADEMIC_TOPICS, question_count=4,
                      total_points=100, difficulty_min=3, difficulty_max=4)
        config.setdefault("duration_minutes", 120)
        if config["duration_minutes"] < sum(ACADEMIC_MINUTES):
            raise GenerationError("למבחן במבנה האקדמי דרושות לפחות 113 דקות לפי אומדן המערכת")
    config = normalize_config(config)
    return track, publication, academic, config


def history(output=OUTPUT, track=None):
    results = []
    pattern = f"{track}/*/history.json" if track else "*/*/history.json"
    for path in sorted(output.glob(pattern)):
        data = load_json(path)
        results.extend(data)
    return results


def build_academic(config, prior):
    curriculum = load_curriculum()
    rng = random.Random(config["seed"])
    catalog = {f["id"]: f for f in FAMILIES}
    old_families = {q["family_id"] for q in prior} if config["avoid_history"] else set()
    old_fingerprints = {q["fingerprint"] for q in prior}
    blueprint = [{"topic": t, "kind": "write", "difficulty": d, "max_minutes": m,
                  "points": p} for t,d,m,p in zip(ACADEMIC_TOPICS,ACADEMIC_DIFFICULTIES,ACADEMIC_MINUTES,ACADEMIC_POINTS)]
    picks = []
    if config["provider"] == "local":
        for topic in ACADEMIC_TOPICS:
            families = [catalog[i] for i in github_families.ACADEMIC[topic] if i not in old_families]
            if not families:
                raise GenerationError("נגמרו משפחות מקוריות בנושא "+topic+"; אפשרו וריאציות או יצירה באמצעות מודל")
            rng.shuffle(families)
            picks.append(families)
    variants = []
    warnings = ["קושי וזמן הם הערכות פדגוגיות. יש לבדוק לפני חלוקה."]
    seen = set(old_fingerprints)
    for label in "AB"[:config["variants"]]:
        if config["provider"] == "local":
            questions = []
            for i, families in enumerate(picks):
                # A/B use the same family, different data. Different exams may
                # choose a different family. Never silently reuse an exact question.
                if label == "B":
                    families = [catalog[variants[0]["questions"][i]["family_id"]]]
                chosen = None
                for f in families:
                    for attempt in range(40):
                        q = f["build"](random.Random(f"{config['seed']}:{label}:{f['id']}:{attempt}"), "write")
                        if fingerprint(q) not in seen:
                            chosen = q
                            break
                    if chosen:
                        break
                if chosen is None:
                    raise GenerationError("לא נותרה וריאציה ייחודית בנושא "+ACADEMIC_TOPICS[i])
                questions.append(chosen)
        else:
            enriched = {**config,"context": config["context"]+"\nAcademic format: exactly four problems in order. Q1 recursion, Q2 strings; Q3 matrices/list algorithm and Q4 lists of dictionaries, both with two dependent function parts. Provide only function signatures plus pass in starter_code. Q3 part points 15/20; Q4 15/15. Specify return shape, sample calls/results, edge cases, permitted tools, and no code outside functions."}
            questions = generate_model_questions(enriched,curriculum,blueprint,
                        [{"title":q["title"],"prompt":q["prompt"][:800]} for q in prior][-80:], label)
        if len(questions)!=4:
            raise GenerationError("נדרשות ארבע שאלות")
        for i,q in enumerate(questions):
            if (q["topic"],q["kind"],q["difficulty"])!=(ACADEMIC_TOPICS[i],"write",ACADEMIC_DIFFICULTIES[i]):
                raise GenerationError("סטייה ממבנה המבחן")
            errors, notes = validate_question(q, config, curriculum)
            if errors:
                raise GenerationError("שאלה לא עברה אימות", errors)
            fp = fingerprint(q)
            if fp in seen:
                raise GenerationError("נמצאה שאלה זהה להיסטוריה")
            seen.add(fp)
            result = verify_trusted_question(q) if config["provider"]=="local" else {
                "status":"static_only","checks":["schema","curriculum","syntax"],
                "warnings":["קוד שנכתב באמצעות מודל לא הורץ. נדרשת בדיקת מורה."]}
            if config["provider"]=="local" and result["status"]!="passed":
                raise GenerationError("פתרון לא עבר הרצה",result["warnings"])
            result["warnings"].extend(notes)
            q.update(id=f"{label}{i+1:02}",points=ACADEMIC_POINTS[i],
                     fingerprint=fp,validation=result)
            for row, points in zip(q["rubric"],allocate_points([r["weight"] for r in q["rubric"]],q["points"])):
                row["points"]=points
            warnings.extend(result["warnings"])
        variants.append({"label":label,"questions":questions,
                         "estimated_minutes":sum(q["estimated_minutes"] for q in questions)})
    if any(v["estimated_minutes"]>config["duration_minutes"] for v in variants):
        raise GenerationError("משך השאלות חורג ממגבלת הזמן")
    if config["variants"]==2:
        warnings.append("גרסאות מקבילות במבנה ובניקוד; לא כוילו על תלמידים.")
    return dict(schema_version=1,id=hashlib.sha256(config["seed"].encode()).hexdigest()[:24],
                title=config["title"],created_at=datetime.now(timezone.utc).isoformat(),
                config=config,variants=variants,warnings=list(dict.fromkeys(warnings)),
                quality={"review_status":"draft","blueprint":blueprint,"coverage":ACADEMIC_TOPICS})


def build_request(request, prior):
    track, publication, academic, config = normalize_request(request)
    if academic:
        exam = build_academic(config, prior)
    else:
        # Keep the history family restriction when requested, otherwise permit
        # new variations while forbidding exact repeats in the persistent repo.
        previous = {q["fingerprint"] for q in prior}
        for attempt in range(8):
            attempt_config = {**config, "seed": config["seed"] + (f":{attempt}" if attempt else "")}
            exam = build_exam(attempt_config, prior)
            if not any(q["fingerprint"] in previous for v in exam["variants"] for q in v["questions"]):
                break
            if config["provider"] != "local":
                raise GenerationError("נמצאה שאלה זהה בהיסטוריה")
        else:
            raise GenerationError("לא נמצאה וריאציה חדשה; הרחיבו את הנושאים")
        if config["provider"] == "local" and any(q["validation"]["status"]!="passed" for v in exam["variants"] for q in v["questions"]):
            raise GenerationError("לא כל פתרונות הקטלוג עברו הרצה; לא נשמר מבחן")
    for v in exam["variants"]:
        if any(q["kind"]!=TRACKS[track][1] for q in v["questions"]):
            raise GenerationError("שילוב סוגי שאלות אסור במסלול")
    return track, publication, academic, exam


def prose(value):
    # Preserve quoted code literals and inline code verbatim. Never insert
    # paragraph breaks into a sample input/output string.
    pieces = re.split(r"(\x60+[^\x60\n]*\x60+|'(?:\\.|[^'\\])*'|\"(?:\\.|[^\"\\])*\")", str(value))
    result = []
    for i, part in enumerate(pieces):
        safe = html.escape(part, quote=False)
        if i % 2:
            if part.startswith(("'", '"')) and not re.search(r"[\u0590-\u05ff]", part):
                safe = '<span dir="ltr"><code>' + safe + '</code></span>'
            result.append(safe)
        else:
            result.append(re.sub(r"([.!?]) +(?=[\u0590-\u05ffA-Za-z])", r"\1\n\n", safe))
    return "".join(result)


def block(code, lang="python"):
    return '<div dir="ltr">\n\n'+code_fence(code,lang)+'\n\n</div>'


def render(exam, track, publication, academic, variant):
    label=variant["label"]
    cfg=exam["config"]
    title=prose(exam["title"])
    nav="[כל המבחנים](../../README.md)"
    if publication=="practice":
        nav+=f" | [לפתרון המלא](solution_{label}.md) | [רמזים ודרכי פתרון](guide_{label}.md)"
    lines=['<div dir="rtl">',"",f"# {title}","",
           f"**מסלול:** {TRACKS[track][0]}","",
           f"**גרסה:** {label}","",f"**משך:** {cfg['duration_minutes']} דקות","",
           f"**ניקוד:** {cfg['total_points']} נקודות","",nav,"","---","","## הנחיות",""]
    if TRACKS[track][1]=="trace":
        lines+=["קראו את הקוד בלי להריץ אותו.","","כתבו את הפלט המדויק ובנו טבלת מעקב משלכם לפי הצורך.",""]
    elif academic:
        lines+=["פתרו בקובץ Python נפרד. השתמשו בחתימות הפונקציות הנתונות ללא שינוי שמות ופרמטרים.","",
                "מותר להוסיף פונקציות עזר. בדיקות יתבצעו מתוך main בלבד.","",
                "אין לכתוב קוד מחוץ לפונקציות. הקפידו על יעילות ומקרי קצה.",""]
    else:
        lines+=["כתבו את התוכנית בעצמכם בהתאם לדרישות. נתוני פתיחה, אם מצורפים, אינם פתרון.","",
                "אין לקבע ערכי דוגמאות כאשר נדרש קלט כללי.",""]
    if cfg["blocked_constructs"]:
        lines+=["**כלים אסורים:** "+prose(", ".join(cfg["blocked_constructs"])),""]
    lines+=[f"**עומק קינון מרבי:** {cfg['max_loop_depth']}","","---",""]
    back=f"[חזרה למבחן](exam_{label}.md) | [כל המבחנים](../../README.md)"
    solution=['<div dir="rtl">',"",f"# פתרון {title} · {label}","",back,""]
    guide=['<div dir="rtl">',"",f"# מדריך תרגול · {title} · {label}","",back+f" | [לפתרון](solution_{label}.md)","",
           "פתחו רמז אחד בלבד בכל פעם.",""]
    for i,q in enumerate(variant["questions"],1):
        head=f"## שאלה {i}: {prose(q['title'])} ({q['points']} נקודות)"
        lines += [head,"",prose(q["prompt"]),""] 
        if q["starter_code"]:
            lines += [block(q["starter_code"]),""]
        if q["sample_input"]:
            lines += ["קלט לדוגמה:","",block(q["sample_input"],"text"),""]
        if academic and exam["config"]["provider"] == "local":
            # The first named example is a public demonstration, not a hidden test.
            for test in q["tests"][:1]:
                if test["name"] == "example":
                    calls = []
                    for line in test["code"].splitlines():
                        if line.startswith("assert ") and " == " in line:
                            call, expected = line[7:].split(" == ", 1)
                            calls += [call, "# " + expected, ""]
                    if calls:
                        lines += ["### דוגמאות הרצה", "", block("\n".join(calls)), ""]
        lines += ["---",""]
        solution += [head,""]
        if q["kind"]=="trace":
            solution += ["### הפלט המדויק","",block(q["answer"],"text"),""]
        else:
            solution += ["### קוד הפתרון","",block(q["solution_code"]),""]
        solution += ["### הסבר","",prose(q["explanation"]),"","### מחוון","",
                     "| קריטריון | נקודות |","| --- | ---: |"]
        for row in q["rubric"]:
            solution.append(f"| {prose(row['criterion']).replace('|','/').replace(chr(10),' ')} | {row['points']} |")
        solution += ["",f"**אימות:** {q['validation']['status']}",""]
        for t in q["tests"]:
            solution += [prose(t["name"]),"",block(t["code"]),""]
        solution += ["---",""]
        guide += [head,""]
        for j,h in enumerate(q["hints"],1):
            guide+=["<details>",f"<summary>רמז {j}</summary>","",prose(h),"","</details>",""]
        for name,field in [("טעויות נפוצות","mistakes"),("דרכי פתרון חלופיות","alternatives")]:
            guide+=["<details>",f"<summary>{name}</summary>",""]
            for h in q[field]:
                guide+=[prose(h),""]
            guide+=["</details>",""]
        guide+=["---",""]
    lines += [nav,"","</div>",""]
    solution += ["## הערות בקרה","",*(prose(w)+"\n" for w in exam["warnings"]),back,"","</div>",""]
    guide += [back,"","</div>",""]
    return "\n".join(lines),"\n".join(solution),"\n".join(guide)


def save_request(request, request_id, output=OUTPUT):
    if not SAFE_ID.fullmatch(request_id):
        raise GenerationError("מזהה בקשה לא תקין")
    track=request["track"]
    if track not in TRACKS:
        raise GenerationError("מסלול לא מוכר")
    destination=output/track/request_id
    if (destination/"manifest.json").exists():
        existing=load_json(destination/"manifest.json")
        expected=hashlib.sha256(json.dumps(request,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
        if existing["request_hash"]!=expected:
            raise GenerationError("המזהה כבר משויך לבקשה אחרת")
        return existing
    prior=history(output,track)
    track,publication,academic,exam=build_request(request,prior)
    entries=[]
    destination.mkdir(parents=True,exist_ok=False)
    for v in exam["variants"]:
        label=v["label"]
        student,solution,guide=render(exam,track,publication,academic,v)
        (destination/f"exam_{label}.md").write_text(student,encoding="utf-8")
        (destination/f"exam_{label}.html").write_bytes(export_bytes(exam,"html","student",label)[0])
        dump(destination/f"exam_{label}.json",public_exam(exam,label))
        if publication=="practice":
            (destination/f"solution_{label}.md").write_text(solution,encoding="utf-8")
            (destination/f"guide_{label}.md").write_text(guide,encoding="utf-8")
            (destination/f"teacher_{label}.html").write_bytes(export_bytes(exam,"html","teacher",label)[0])
            dump(destination/f"teacher_{label}.json",{**exam,"variants":[v]})
        entries.append({"label":label,"exam":f"exam_{label}.md","html":f"exam_{label}.html",
                        **({"solution":f"solution_{label}.md","guide":f"guide_{label}.md","teacher":f"teacher_{label}.html"} if publication=="practice" else {})})
    # Store only metadata when student_only. No solution, tests, answer or
    # model-generated source is committed in the history file.
    past=[{"family_id":q["family_id"],"fingerprint":q["fingerprint"],"title":q["title"],"prompt":q["prompt"],
           "starter_code":q["starter_code"]} for v in exam["variants"] for q in v["questions"]]
    dump(destination/"history.json",past)
    manifest={"version":1,"id":request_id,"track":track,"title":exam["title"],
              "created_at":exam["created_at"],"publication":publication,
              "provider":exam["config"]["provider"],"academic_format":academic,
              "profile":exam["config"]["profile"],"topics":exam["config"]["topics"],
              "difficulty":[exam["config"]["difficulty_min"],exam["config"]["difficulty_max"]],
              "question_count":exam["config"]["question_count"],
              "duration_minutes":exam["config"]["duration_minutes"],"total_points":exam["config"]["total_points"],
              "validation":"passed" if exam["config"]["provider"]=="local" else "static_only",
              "variants":entries,"path":str(destination.relative_to(output)),
              "request_hash":hashlib.sha256(json.dumps(request,sort_keys=True,ensure_ascii=False).encode()).hexdigest()}
    lines=["# "+prose(manifest["title"]),"",f"**מסלול:** {TRACKS[track][0]}","",
           f"**מקור:** {manifest['provider']} | **אימות:** {manifest['validation']}","",
           "המאגר ציבורי. אין לראות בקבצים מבחן חסוי.",""]
    for entry in entries:
        links=[f"[מבחן {entry['label']}]({entry['exam']})",f"[הדפסה]({entry['html']})"]
        if "solution" in entry:
            links += [f"[פתרון]({entry['solution']})",f"[רמזים]({entry['guide']})",f"[עותק מורה]({entry['teacher']})"]
        lines+=[" | ".join(links),""]
    (destination/"README.md").write_text("\n".join(lines),encoding="utf-8")
    dump(destination/"manifest.json",manifest)
    return manifest


def request_from_event(event, event_name, actor):
    if event_name=="issues":
        issue=event.get("issue",{})
        if issue.get("user",{}).get("login")!="dvicabi" or issue.get("author_association")!="OWNER":
            raise GenerationError("רק בעל המאגר רשאי ליצור מבחן")
        if not issue.get("title","").startswith("[EXAMGEN] "):
            raise GenerationError("לא בקשת מבחן")
        body=issue.get("body") or ""
        if len(body)>15000:
            raise GenerationError("בקשה גדולה מדי")
        return json.loads(body),f"issue-{issue['number']}"
    if event_name=="workflow_dispatch" and actor=="dvicabi":
        data=event["inputs"]
        config={"profile":data["profile"],"title":data["title"] or TRACKS[data["track"]][0],
                "question_count":int(data["count"]),"duration_minutes":int(data["minutes"]),
                "difficulty_min":int(data["difficulty_min"]),"difficulty_max":5,
                "variants":int(data["variants"]),"provider":data["provider"]}
        if data.get("topics","").strip():
            config["topics"]=[t.strip() for t in data["topics"].split(",") if t.strip()]
        return {"version":1,"track":data["track"],"publication":data["publication"],"config":config},f"run-{os.environ['GITHUB_RUN_ID']}"
    raise GenerationError("אירוע לא מורשה")


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--event",type=Path)
    parser.add_argument("--request",type=Path)
    parser.add_argument("--id")
    parser.add_argument("--output",type=Path,default=OUTPUT)
    parser.add_argument("--result",type=Path,required=True)
    args=parser.parse_args()
    try:
        if args.event:
            if os.environ.get("GITHUB_REPOSITORY")!=REPO or os.environ.get("GITHUB_REF")!="refs/heads/main":
                raise GenerationError("נדרש המאגר וענף main המקוריים")
            request,request_id=request_from_event(load_json(args.event),os.environ.get("GITHUB_EVENT_NAME"),os.environ.get("GITHUB_ACTOR"))
        else:
            if not args.request or not args.id:
                raise GenerationError("חסרה בקשת בדיקה")
            request,request_id=load_json(args.request),args.id
        manifest=save_request(request,request_id,args.output)
        dump(args.result,{"ok":True,"manifest":manifest})
        print(f"Generated {manifest['path']}")
        return 0
    except (GenerationError,ValueError,OSError,KeyError,TypeError) as exc:
        # No raw API output, tokens or source text in logs/comments.
        dump(args.result,{"ok":False,"error":str(exc)[:800],
                          "details":[str(x)[:400] for x in getattr(exc,"details",[])[:5]]})
        print("Generation rejected:",str(exc)[:300],file=sys.stderr)
        return 1


if __name__=="__main__":
    raise SystemExit(main())
