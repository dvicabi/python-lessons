"""Build only the public instructor form, catalog, and student HTML previews."""
import argparse
import json
from pathlib import Path
import shutil
from examgen import github_families
from examgen.curriculum import load_curriculum
from examgen.engine import family_metadata
from examgen.github_exams import OUTPUT, TRACKS

ROOT = Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    target=args.output
    target.mkdir(parents=True,exist_ok=True)
    site=target/"exam-generator"
    site.mkdir(exist_ok=True)
    for name in ("index.html","style.css","app.js"):
        shutil.copy2(ROOT/"pages"/name,site/name)
    catalog={"curriculum":load_curriculum(),"families":family_metadata(),"tracks":TRACKS}
    (site/"catalog.json").write_text(json.dumps(catalog,ensure_ascii=False),encoding="utf-8")
    exams=[]
    for file in sorted(OUTPUT.glob("*/*/manifest.json")):
        m=json.loads(file.read_text(encoding="utf-8"))
        exams.append(m)
        dest=site/"exams"/m["path"]
        dest.mkdir(parents=True,exist_ok=True)
        for v in m["variants"]:
            name=v["html"]
            if name not in ("exam_A.html","exam_B.html"):
                raise ValueError("Unexpected student file")
            shutil.copy2(file.parent/name,dest/name)
    exams.sort(key=lambda m:m["created_at"],reverse=True)
    (site/"exams.json").write_text(json.dumps(exams,ensure_ascii=False),encoding="utf-8")
    (target/".nojekyll").write_text("",encoding="utf-8")
    (target/"index.html").write_text('<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=exam-generator/"><title>מחולל מבחני Python</title><a href="exam-generator/">מחולל מבחנים</a></html>',encoding="utf-8")
    print(f"Built GitHub Pages site with {len(exams)} exam packages")
if __name__=="__main__":
    main()
