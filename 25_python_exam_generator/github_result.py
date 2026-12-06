"""Post only the result of an authorized generation request."""
import json
import os
from pathlib import Path
import subprocess

def main():
    path = Path(os.environ["RESULT_FILE"])
    data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {"ok": False, "error": "ההרצה נכשלה לפני יצירת קבצים"}
    published = os.environ.get("PUBLISHED") == "success" and data.get("ok")
    repo = "https://github.com/dvicabi/python-lessons"
    if published:
        m = data["manifest"]
        folder = repo + "/tree/main/25_python_exam_generator/generated/" + m["path"]
        base = repo + "/blob/main/25_python_exam_generator/generated/" + m["path"]
        lines = ["המבחן נוצר ונשמר ב־GitHub.", "", f"[כל קובצי המבחן]({folder})", "",
                 "מצב אימות: " + m["validation"], ""]
        for v in m["variants"]:
            links = [f"[מבחן {v['label']}]({base}/{v['exam']})"]
            if "solution" in v:
                links += [f"[פתרון]({base}/{v['solution']})", f"[רמזים]({base}/{v['guide']})"]
            lines.append(" | ".join(links))
        lines += ["", "המאגר ציבורי. אין לראות בקבצים חומר חסוי."]
        body = "\n".join(lines)
    else:
        error = str(data.get("error","לא ניתן היה לשמור את הקבצים ב־GitHub"))
        error = error.replace("<","‹").replace(">","›").replace("@","＠").replace("\u0000","")
        body = "המבחן לא נשמר. אפשר לתקן את המפרט ולשלוח בקשה חדשה.\n\n" + error[:800]
        if data.get("details"):
            body += "\n\n" + "\n".join(str(s).replace("@","＠").replace("<","‹").replace(">","›")[:400] for s in data["details"][:5])
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as f:
            f.write(body+"\n")
    issue = os.environ.get("ISSUE_NUMBER","")
    if issue.isdigit():
        subprocess.run(["gh","issue","comment",issue,"--repo","dvicabi/python-lessons","--body",body],check=True)
        if published:
            subprocess.run(["gh","issue","close",issue,"--repo","dvicabi/python-lessons","--reason","completed"],check=True)
    print("Published" if published else "Not published")

if __name__ == "__main__":
    main()
