"""Fail clearly when requested assessments contradict the teaching boundary."""
import secrets

from .curriculum import KINDS, load_curriculum, topic_closure


class GenerationError(ValueError):
    def __init__(self, message, details=None):
        super().__init__(message)
        self.details = details or []


def normalize_config(raw, curriculum=None):
    curriculum = curriculum or load_curriculum()
    if not isinstance(raw, dict):
        raise GenerationError("ההגדרות חייבות להיות אובייקט JSON")
    profiles = {p["id"]: p for p in curriculum["profiles"]}
    profile_id = raw.get("profile", "school_loops")
    if not isinstance(profile_id, str) or profile_id not in profiles:
        raise GenerationError("מסלול לא מוכר")
    p = profiles[profile_id]
    c = {
        "title": raw.get("title", "מבחן תרגול בפייתון"), "profile": profile_id,
        "topics": raw.get("topics", p["default_targets"]),
        "learned_topics": raw.get("learned_topics", p["default_topics"]),
        "kinds": raw.get("kinds", [k["id"] for k in KINDS]),
        "difficulty_min": raw.get("difficulty_min", 1), "difficulty_max": raw.get("difficulty_max", 5),
        "question_count": raw.get("question_count", p.get("default_question_count", 4)),
        "duration_minutes": raw.get("duration_minutes", p.get("default_duration_minutes", 60)),
        "total_points": raw.get("total_points", 100), "seed": raw.get("seed", ""),
        "provider": raw.get("provider", "local"), "variants": raw.get("variants", 1),
        "blocked_constructs": raw.get("blocked_constructs", p["blocked_constructs"]),
        "max_loop_depth": raw.get("max_loop_depth", p["max_loop_depth"]),
        "avoid_history": raw.get("avoid_history", True), "context": raw.get("context", ""),
    }
    for key, limits in {"difficulty_min": (1, 5), "difficulty_max": (1, 5), "question_count": (1, 20),
                        "duration_minutes": (5, 360), "total_points": (1, 1000),
                        "variants": (1, 2), "max_loop_depth": (0, 3)}.items():
        lo, hi = limits
        if type(c[key]) is not int or not lo <= c[key] <= hi:
            raise GenerationError(f"{key}: נדרש מספר שלם בין {lo} ל־{hi}")
    if c["seed"] is None:
        c["seed"] = ""
    for key, max_len in [("title", 180), ("seed", 120), ("context", 3000)]:
        if not isinstance(c[key], str) or len(c[key]) > max_len:
            raise GenerationError(f"ערך לא תקין: {key}")
    if not c["seed"]:
        c["seed"] = secrets.token_hex(6)
    if not c["title"].strip():
        raise GenerationError("יש לתת כותרת למבחן")
    if type(c["avoid_history"]) is not bool:
        raise GenerationError("avoid_history חייב להיות ערך בוליאני")
    topic_ids = {t["id"] for t in curriculum["topics"]}
    for key in ["topics", "learned_topics", "kinds", "blocked_constructs"]:
        if not isinstance(c[key], list) or any(not isinstance(x, str) for x in c[key]) or len(c[key]) > 100:
            raise GenerationError(f"רשימה לא תקינה: {key}")
        c[key] = list(dict.fromkeys(c[key]))
    if not c["topics"] or not c["kinds"]:
        raise GenerationError("יש לבחור לפחות נושא יעד אחד וסוג שאלה אחד")
    if (set(c["topics"]) | set(c["learned_topics"])) - topic_ids:
        raise GenerationError("נבחר נושא שאינו קיים במפת הלימוד")
    if set(c["kinds"]) - {k["id"] for k in KINDS}:
        raise GenerationError("סוג שאלה לא מוכר")
    known_blocks = topic_ids | {"break", "continue", "global", "nonlocal", "decorators", "imports", "with", "sort", "file_write"}
    if set(c["blocked_constructs"]) - known_blocks:
        raise GenerationError("כלי חסום לא מוכר", sorted(set(c["blocked_constructs"]) - known_blocks))
    required = topic_closure(c["topics"], curriculum)
    missing = required - set(c["learned_topics"])
    if missing:
        raise GenerationError("יש פער בין נושאי היעד לבין מה שסומן כנלמד", sorted(missing))
    missing = topic_closure(c["learned_topics"], curriculum) - set(c["learned_topics"])
    if missing:
        raise GenerationError("חסרות דרישות קדם ברשימת הנושאים שנלמדו", sorted(missing))
    if len(c["topics"]) > c["question_count"]:
        raise GenerationError("כדי לכסות כל נושא יעד, מספר השאלות צריך להיות לפחות מספר הנושאים")
    if c["difficulty_min"] > c["difficulty_max"]:
        raise GenerationError("טווח הקושי הפוך")
    if c["total_points"] < c["question_count"]:
        raise GenerationError("נדרשת לפחות נקודה אחת לכל שאלה")
    if not isinstance(c["provider"], str) or c["provider"] not in {"local", "openai", "import"}:
        raise GenerationError("ספק יצירה לא מוכר")
    return c
