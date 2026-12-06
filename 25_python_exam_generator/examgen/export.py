"""Allow-list student exports: no answer data in HTML, JSON, Markdown, or ZIP."""
import copy
import html
import io
import json
import re
import zipfile

from .config import GenerationError
from .curriculum import load_curriculum

STUDENT_FIELDS = {"id", "topic", "kind", "difficulty", "title", "prompt", "starter_code",
                  "sample_input", "estimated_minutes", "choices", "points"}


def select_variant(exam, label):
    for variant in exam["variants"]:
        if variant["label"] == label:
            return variant
    raise GenerationError("גרסת המבחן אינה קיימת")


def public_exam(exam, variant="A"):
    v = select_variant(exam, variant)
    return {"id": exam["id"], "title": exam["title"], "variant": variant,
            "duration_minutes": exam["config"]["duration_minutes"], "total_points": exam["config"]["total_points"],
            "instructions": student_instructions(exam),
            "questions": [{k: copy.deepcopy(q[k]) for k in STUDENT_FIELDS if k in q} for q in v["questions"]]}


def student_instructions(exam):
    config = exam["config"]
    lines = ["קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת."]
    blocked = config["blocked_constructs"]
    if blocked:
        names = {topic["id"]: topic["label"] for topic in load_curriculum()["topics"]}
        names.update({"global": "global", "nonlocal": "nonlocal", "decorators": "דקורטורים",
                      "imports": "ייבוא ספריות", "with": "with", "sort": "מיון מובנה",
                      "file_write": "כתיבה לקבצים", "advanced_arguments": "פרמטרים מתקדמים (*args, **kwargs)"})
        lines.append("אין להשתמש בכלים הבאים: " + ", ".join(names.get(item, item) for item in blocked) + ".")
    lines.append(f"עומק קינון לולאות מרבי: {config['max_loop_depth']}." if config["max_loop_depth"]
                 else "במבחן זה אין להשתמש בלולאות.")
    if any(q["kind"] == "trace" for v in exam["variants"] for q in v["questions"]):
        lines.append("בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.")
    return lines


def code_fence(code, language="python"):
    fence = "`" * max(3, max((len(s) for s in re.findall(r"`+", code)), default=0) + 1)
    body = code if code.endswith("\n") else code + "\n"
    return f"{fence}{language}\n{body}{fence}"


def export_markdown(exam, audience="student", variant="A"):
    if audience not in {"student", "teacher"}:
        raise GenerationError("קהל יעד לא תקין")
    v = select_variant(exam, variant)
    lines = ['<div dir="rtl">', "", f"# {exam['title']}", "", f"גרסה {variant} · {exam['config']['duration_minutes']} דקות · {exam['config']['total_points']} נקודות", ""]
    if audience == "teacher":
        lines.extend(["**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**", ""])
    lines.extend(student_instructions(exam))
    for i, q in enumerate(v["questions"], 1):
        lines.extend(["", f"## שאלה {i}: {q['title']} ({q['points']} נקודות)", "", q["prompt"], ""])
        if q["starter_code"]:
            lines.extend([code_fence(q["starter_code"]), ""])
        if q.get("sample_input"):
            lines.extend(["קלט לדוגמה:", "", code_fence(q["sample_input"], "text"), ""])
        if q["choices"]:
            lines.extend(f"{j}. {choice}" for j, choice in enumerate(q["choices"], 1))
            lines.append("")
        if audience == "teacher":
            answer = code_fence(q["answer"], "text") if q["kind"] == "trace" else q["answer"]
            lines.extend(["### פתרון והסבר", "", answer, ""])
            if q["kind"] == "mcq":
                lines.extend([f"תשובה נכונה: {q['correct_choice'] + 1}", ""])
            if q["solution_code"]:
                lines.extend([code_fence(q["solution_code"]), ""])
            lines.extend([q["explanation"], ""])
            for heading, field in [("רמזים מדורגים", "hints"), ("טעויות נפוצות", "mistakes"), ("דרך חלופית", "alternatives")]:
                lines.extend([f"### {heading}", ""])
                lines.extend(f"- {item}" for item in q[field])
                lines.append("")
            lines.extend(["### מחוון", "", "| קריטריון | נקודות |", "| --- | ---: |"])
            lines.extend(f"| {r['criterion'].replace('|', '/')} | {r['points']} |" for r in q["rubric"])
            lines.extend(["", "### בדיקות פתרון", "", f"מצב: {q['validation']['status']}", ""])
            for test in q["tests"]:
                lines.extend([test["name"], "", code_fence(test["code"]), ""])
    if audience == "teacher":
        lines.extend(["", "## הערות בקרת איכות", ""])
        lines.extend(f"- {w}" for w in exam["warnings"])
    lines.extend(["", "</div>", ""])
    return "\n".join(lines)


PRINT_CSS = """*{box-sizing:border-box}body{margin:0;background:#edf1f4;color:#152638;font:17px/1.75 Arial,sans-serif}main{max-width:900px;background:white;margin:28px auto;padding:48px}h1{line-height:1.3;font-size:32px}h2{font-size:22px;margin-top:2em;border-bottom:1px solid #dce5e8;padding-bottom:.5em}h3{font-size:17px;color:#235f64}pre{direction:ltr;text-align:left;unicode-bidi:embed;white-space:pre-wrap;overflow-wrap:anywhere;background:#f1f5f8;padding:16px;border:1px solid #dce5e8;border-radius:8px;font:14px/1.55 monospace;break-inside:avoid}p{white-space:pre-wrap}table{width:100%;border-collapse:collapse}td,th{border:1px solid #dce5e8;padding:8px;text-align:right}.meta{color:#526c7e}.notice{padding:12px;border:1px solid #d4aa50;background:#fff9e8}.space{height:110px;border-bottom:1px dotted #ced7df}li{margin:.4em 0}@media print{body{background:white;font-size:12pt}main{margin:0;padding:0;max-width:none}.notice{background:white}pre{font-size:10pt}h2,h3{break-after:avoid}.space{height:100px}@page{size:A4;margin:17mm}}"""


def export_html(exam, audience="student", variant="A"):
    if audience not in {"student", "teacher"}:
        raise GenerationError("קהל יעד לא תקין")
    esc = html.escape
    v = select_variant(exam, variant)
    body = [f"<h1>{esc(exam['title'])}</h1>", f'<p class="meta">גרסה {variant} · {exam["config"]["duration_minutes"]} דקות · {exam["config"]["total_points"]} נקודות</p>']
    if audience == "teacher":
        body.append('<p class="notice">עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.</p>')
    else:
        body.append('<p>שם: ____________________ &nbsp; כיתה: __________ &nbsp; תאריך: __________</p>')
    body.extend(f"<p>{esc(line)}</p>" for line in student_instructions(exam))
    for i, q in enumerate(v["questions"], 1):
        body.extend([f"<h2>שאלה {i}: {esc(q['title'])} <small>({q['points']} נקודות)</small></h2>", f"<p>{esc(q['prompt'])}</p>"])
        if q["starter_code"]:
            body.append(f"<pre><code>{esc(q['starter_code'])}</code></pre>")
        if q.get("sample_input"):
            body.append(f"<p>קלט לדוגמה:</p><pre>{esc(q['sample_input'])}</pre>")
        if q["choices"]:
            body.append("<ol>" + "".join(f"<li>{esc(c)}</li>" for c in q["choices"]) + "</ol>")
        if audience == "student":
            body.append('<div class="space" aria-label="מקום לפתרון"></div>')
            continue
        body.append(f"<h3>פתרון והסבר</h3><p>{esc(q['answer'])}</p>")
        if q["kind"] == "mcq":
            body.append(f"<p>תשובה נכונה: {q['correct_choice'] + 1}</p>")
        if q["solution_code"]:
            body.append(f"<pre><code>{esc(q['solution_code'])}</code></pre>")
        body.append(f"<p>{esc(q['explanation'])}</p>")
        for heading, field in [("רמזים מדורגים", "hints"), ("טעויות נפוצות", "mistakes"), ("דרך חלופית", "alternatives")]:
            body.append(f"<h3>{heading}</h3><ol>" + "".join(f"<li>{esc(s)}</li>" for s in q[field]) + "</ol>")
        body.append("<h3>מחוון</h3><table><thead><tr><th>קריטריון</th><th>נקודות</th></tr></thead><tbody>" + "".join(f"<tr><td>{esc(r['criterion'])}</td><td>{r['points']}</td></tr>" for r in q["rubric"]) + "</tbody></table>")
        body.append(f"<h3>בדיקות פתרון</h3><p>{esc(q['validation']['status'])}</p>")
        for test in q["tests"]:
            body.append(f"<p>{esc(test['name'])}</p><pre><code>{esc(test['code'])}</code></pre>")
    if audience == "teacher":
        body.append("<h2>הערות בקרת איכות</h2><ul>" + "".join(f"<li>{esc(w)}</li>" for w in exam["warnings"]) + "</ul>")
    return f'<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(exam["title"])}</title><style>{PRINT_CSS}</style></head><body><main>{"".join(body)}</main></body></html>'


def export_bytes(exam, fmt="html", audience="student", variant="A"):
    if audience not in {"student", "teacher"}:
        raise GenerationError("קהל יעד לא תקין")
    select_variant(exam, variant)
    if fmt == "html":
        return export_html(exam, audience, variant).encode(), "text/html; charset=utf-8"
    if fmt == "md":
        return export_markdown(exam, audience, variant).encode(), "text/markdown; charset=utf-8"
    if fmt == "json":
        payload = public_exam(exam, variant) if audience == "student" else {**exam, "variants": [select_variant(exam, variant)]}
        return json.dumps(payload, ensure_ascii=False, indent=2).encode(), "application/json; charset=utf-8"
    if fmt == "zip":
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as archive:
            for v in exam["variants"]:
                label = v["label"]
                for ext in ["html", "md", "json"]:
                    archive.writestr(f"{audience}_{label}.{ext}", export_bytes(exam, ext, audience, label)[0])
            if audience == "teacher":
                archive.writestr("README.txt", "עותק מורה. אין להעביר חבילה זו לתלמידים.\nבדיקות קוד של מודל לא הורצו. ניתן לבדוק בסביבה מבודדת לאחר קריאה.\n")
        return buf.getvalue(), "application/zip"
    raise GenerationError("פורמט ייצוא אינו נתמך")
