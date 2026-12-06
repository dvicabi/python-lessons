"""Local teacher-only SQLite archive. Generated private exams stay out of Git."""
import json
import os
from pathlib import Path
import re
import sqlite3

from .curriculum import ROOT


class ExamStore:
    def __init__(self, path=None):
        self.path = Path(path or os.environ.get("EXAMGEN_DB", str(ROOT / "data" / "exams.sqlite3")))
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS exams (id TEXT PRIMARY KEY, title TEXT NOT NULL, created_at TEXT NOT NULL, profile TEXT NOT NULL, provider TEXT NOT NULL, question_count INTEGER NOT NULL, body TEXT NOT NULL)")

    def connect(self):
        return sqlite3.connect(self.path, timeout=15)

    def save(self, exam):
        with self.connect() as conn:
            conn.execute("INSERT INTO exams VALUES (?,?,?,?,?,?,?)", (exam["id"], exam["title"], exam["created_at"],
                exam["config"]["profile"], exam["config"]["provider"], exam["config"]["question_count"],
                json.dumps(exam, ensure_ascii=False)))

    def get(self, exam_id):
        if not re.fullmatch(r"[a-f0-9]{24}", exam_id):
            raise KeyError("מזהה מבחן אינו תקין")
        with self.connect() as conn:
            row = conn.execute("SELECT body FROM exams WHERE id=?", (exam_id,)).fetchone()
        if row is None:
            raise KeyError("המבחן לא נמצא")
        return json.loads(row[0])

    def list(self, limit=100):
        with self.connect() as conn:
            rows = conn.execute("SELECT id,title,created_at,profile,provider,question_count FROM exams ORDER BY created_at DESC, rowid DESC LIMIT ?", (limit,)).fetchall()
        keys = ("id", "title", "created_at", "profile", "provider", "question_count")
        return [dict(zip(keys, row)) for row in rows]

    def prior_questions(self, limit=200):
        with self.connect() as conn:
            rows = conn.execute("SELECT body FROM exams ORDER BY rowid DESC LIMIT ?", (limit,)).fetchall()
        return [q for row in rows for v in json.loads(row[0])["variants"] for q in v["questions"]]
