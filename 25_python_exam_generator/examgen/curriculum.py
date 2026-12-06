"""Load the auditable, editable teaching map; never load the old exams."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KINDS = [
    {"id": "write", "label": "כתיבת קוד"},
    {"id": "trace", "label": "מעקב ופלט"},
    {"id": "debug", "label": "איתור ותיקון שגיאה"},
    {"id": "complete", "label": "השלמת קוד"},
    {"id": "explain", "label": "הסבר והנמקה"},
    {"id": "improve", "label": "שיפור פתרון"},
    {"id": "mcq", "label": "בחירה מרובה"},
    {"id": "project", "label": "משימה יישומית"},
]


def load_curriculum():
    return json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))


def topic_closure(topic_ids, curriculum=None):
    curriculum = curriculum or load_curriculum()
    topics = {t["id"]: t for t in curriculum["topics"]}
    result, visiting = set(), set()

    def visit(topic):
        if topic not in topics:
            raise ValueError(f"נושא לא מוכר: {topic}")
        if topic in visiting:
            raise ValueError(f"מעגל בדרישות הקדם: {topic}")
        if topic in result:
            return
        visiting.add(topic)
        for prerequisite in topics[topic]["prerequisites"]:
            visit(prerequisite)
        visiting.remove(topic)
        result.add(topic)

    for topic in topic_ids:
        visit(topic)
    return result
