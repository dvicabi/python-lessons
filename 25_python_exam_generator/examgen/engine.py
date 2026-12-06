"""Build balanced assessments, enforce boundaries, and fail without partial saves."""
import copy
from datetime import datetime, timezone
import hashlib
import json
import random
import secrets

from .catalog import FAMILIES
from .config import GenerationError, normalize_config
from .curriculum import load_curriculum, topic_closure
from .providers import SYSTEM_PROMPT, generate_model_questions
from .schema import GENERATION_SCHEMA
from .validation import fingerprint, too_similar, validate_question, verify_trusted_question


def family_metadata():
    return [{k: v for k, v in f.items() if k != "build"} for f in FAMILIES]


def allocate_points(weights, total):
    """Largest remainder allocation, preserving exact total without floating errors."""
    if not weights or sum(weights) <= 0:
        raise GenerationError("משקלי ניקוד אינם תקינים")
    denominator = sum(weights)
    allocation = [total * w // denominator for w in weights]
    remainder = total - sum(allocation)
    order = sorted(range(len(weights)), key=lambda i: (-(total * weights[i] % denominator), i))
    for i in order[:remainder]:
        allocation[i] += 1
    return allocation


def _question_points(weights, total):
    # Every question earns >=1; rubric rows may legitimately get zero in tiny totals.
    return [1 + p for p in allocate_points(weights, total - len(weights))]


def _check(q, config, curriculum, label):
    errors, warnings = validate_question(q, config, curriculum)
    if errors:
        raise GenerationError(f"שאלה לא עמדה בבדיקת האיכות ({label})", errors)
    return warnings


def _local_selection(config, curriculum, prior, rng):
    used_before = {q.get("family_id") for q in prior} if config["avoid_history"] else set()
    learned = set(config["learned_topics"])
    candidates, rejected = [], []
    for family in FAMILIES:
        if family["id"] in used_before or family["topic"] not in config["topics"]:
            continue
        if not config["difficulty_min"] <= family["difficulty"] <= config["difficulty_max"]:
            continue
        if topic_closure(family["concepts"] + [family["topic"]], curriculum) - learned:
            continue
        kinds = [k for k in config["kinds"] if k in family["kinds"]]
        rng.shuffle(kinds)
        valid = []
        for kind in kinds:
            seed = str(rng.getrandbits(64))
            q = family["build"](random.Random(seed), kind)
            errors, warnings = validate_question(q, config, curriculum)
            if not errors:
                valid.append((kind, seed, q, warnings))
            else:
                rejected.append(f"{family['id']}/{kind}: " + "; ".join(errors))
        if valid:
            candidates.append((family, valid))
    if len(candidates) < config["question_count"]:
        raise GenerationError(
            f"בהגדרות האלה זמינות {len(candidates)} משפחות שאלות מקומיות שונות; התבקשו {config['question_count']}. "
            "אפשר להרחיב נושאים/סוגים/קושי, להפחית שאלות, לאפשר חזרה על משפחות או לבחור יצירה באמצעות מודל.",
            rejected[:6])
    by_topic = {t: [x for x in candidates if x[0]["topic"] == t] for t in config["topics"]}
    for topic, options in by_topic.items():
        if not options:
            raise GenerationError(f"אין משפחה מקומית זמינה לנושא {topic} תחת המגבלות שנבחרו")

    def pick_kinds(selected):
        picked, kinds = [], set()
        for family, versions in selected:
            variant = min(versions, key=lambda v: v[0] in kinds)
            kinds.add(variant[0])
            picked.append((family, variant))
        return picked

    # Keep the provably shortest feasible set as a fallback; search reproducibly
    # for a broader difficulty/type mix instead of always taking easy questions.
    best, best_score, shortest = None, None, None
    for attempt in range(180):
        chosen = [min(xs, key=lambda x: x[0]["minutes"]) if attempt == 0 else rng.choice(xs)
                  for xs in by_topic.values()]
        used = {x[0]["id"] for x in chosen}
        extras = [x for x in candidates if x[0]["id"] not in used]
        if attempt == 0:
            extras.sort(key=lambda x: x[0]["minutes"])
        else:
            rng.shuffle(extras)
        chosen.extend(extras[:config["question_count"] - len(chosen)])
        rng.shuffle(chosen)
        picked = pick_kinds(chosen)
        minutes = sum(v[2]["estimated_minutes"] for _, v in picked)
        shortest = minutes if shortest is None else min(shortest, minutes)
        if minutes > config["duration_minutes"]:
            continue
        difficulties = {f["difficulty"] for f, _ in picked}
        kinds = {v[0] for _, v in picked}
        topic_counts = [sum(f["topic"] == t for f, _ in picked) for t in config["topics"]]
        score = (len(difficulties), len(kinds), max(difficulties) - min(difficulties),
                 -sum(n*n for n in topic_counts), -abs(minutes - config["duration_minutes"] * .8))
        if best_score is None or score > best_score:
            best, best_score = picked, score
    if best is None:
        raise GenerationError(f"המפרט דורש לפחות {shortest} דקות פתרון משוערות. הגדילו משך או הפחיתו שאלות")
    return best


def _blueprint(config, rng):
    topics = list(config["topics"])
    kinds = list(config["kinds"])
    rng.shuffle(topics)
    rng.shuffle(kinds)
    low, high, count = config["difficulty_min"], config["difficulty_max"], config["question_count"]
    spread = [low + round(i * (high - low) / max(1, count - 1)) for i in range(count)]
    return [{"topic": topics[i % len(topics)], "kind": kinds[i % len(kinds)],
             "difficulty": spread[i % len(spread)], "max_minutes": max(1, config["duration_minutes"] // config["question_count"])}
            for i in range(config["question_count"])]


def prepare_authoring_request(raw_config):
    """A complete writing brief for manual use in any chat, with no API call."""
    if not isinstance(raw_config, dict):
        raise GenerationError("ההגדרות חייבות להיות אובייקט JSON")
    curriculum = load_curriculum()
    config = normalize_config({**raw_config, "provider": "import"}, curriculum)
    blueprint = _blueprint(config, random.Random(config["seed"]))
    topics = [t for t in curriculum["topics"] if t["id"] in config["learned_topics"]]
    request = {"config": config, "blueprint": blueprint, "learned_topics": topics,
               "prompt": SYSTEM_PROMPT,
               "response_schema": {"type": "object", "properties": {"variants": {"type": "array", "items": {
                   "type": "object", "properties": {"label": {"type": "string", "enum": ["A", "B"]},
                   "questions": GENERATION_SCHEMA["properties"]["questions"]}, "required": ["label", "questions"],
                   "additionalProperties": False}}}, "required": ["variants"], "additionalProperties": False}}
    text = ("כתוב מבחן חדש בפייתון לפי המפרט המצורף. אין לשכתב שאלות ממבחנים קיימים.\n"
            "החזר קובץ JSON יחיד, ללא גדרות קוד, במבנה response_schema. "
            "צור בדיוק config.variants גרסאות, A ואחריה B לפי הצורך, ובכל אחת שאלה לכל slot לפי הסדר. "
            "אותו blueprint חל על כל גרסה. אין לשנות את config. "
            "כל הוראות SYSTEM_PROMPT חלות.\n\n" + json.dumps(request, ensure_ascii=False, indent=2))
    return {"request": request, "text": text}


def build_exam(raw_config, prior_questions=None, *, supplied_variants=None):
    curriculum = load_curriculum()
    config = normalize_config(raw_config, curriculum)
    if config["provider"] == "import":
        if not isinstance(supplied_variants, list) or len(supplied_variants) != config["variants"]:
            raise GenerationError("קובץ הייבוא אינו מכיל את מספר הגרסאות שבמפרט")
        for i, variant in enumerate(supplied_variants):
            if not isinstance(variant, dict) or variant.get("label") != "AB"[i] or not isinstance(variant.get("questions"), list):
                raise GenerationError("מבנה גרסאות הייבוא אינו תקין; נדרשים label ו־questions בסדר A,B")
            if set(variant) != {"label", "questions"}:
                raise GenerationError("גרסה מיובאת כוללת שדות שאינם חלק ממפרט הכתיבה")
    elif supplied_variants is not None:
        raise GenerationError("ייבוא שאלות דורש מצב import")
    prior = prior_questions or []
    rng = random.Random(config["seed"])
    warnings, variants = [], []
    local_picks = _local_selection(config, curriculum, prior, rng) if config["provider"] == "local" else None
    blueprint = _blueprint(config, rng) if local_picks is None else [
        {"topic": f["topic"], "kind": v[0], "difficulty": f["difficulty"], "family_id": f["id"]}
        for f, v in local_picks]
    for v_index in range(config["variants"]):
        label = "AB"[v_index]
        questions = []
        if local_picks is not None:
            for family, (kind, base_seed, base_q, _) in local_picks:
                q = copy.deepcopy(base_q)
                if v_index:
                    for attempt in range(20):
                        q = copy.deepcopy(family["build"](random.Random(f"{base_seed}:B:{attempt}"), kind))
                        if fingerprint(q) != fingerprint(base_q):
                            break
                    else:
                        raise GenerationError(f"למשפחה {family['id']} אין גרסה מקבילה שונה. בחרו גרסה אחת או הרחיבו סוגי שאלות")
                local_warnings = _check(q, config, curriculum, family["id"])
                result = verify_trusted_question(q)
                if result["status"] == "failed":
                    raise GenerationError("בדיקות פתרון מקומי נכשלו; המבחן לא נשמר", result["warnings"])
                result["warnings"].extend(local_warnings)
                q["validation"] = result
                questions.append(q)
        else:
            summaries = [{"title": q["title"], "prompt": q["prompt"][:800]} for q in prior] if config["avoid_history"] else []
            if variants:
                summaries.extend({"title": q["title"], "prompt": q["prompt"][:800]} for q in variants[0]["questions"])
            questions = (copy.deepcopy(supplied_variants[v_index]["questions"]) if config["provider"] == "import"
                         else generate_model_questions(config, curriculum, blueprint, summaries, label))
            if len(questions) != config["question_count"]:
                raise GenerationError("המודל החזיר מספר שאלות שאינו תואם לבקשה")
            for i, q in enumerate(questions):
                slot = blueprint[i]
                local_warnings = _check(q, config, curriculum, f"{label}{i+1}")
                if any(q[field] != slot[field] for field in ("topic", "kind", "difficulty")):
                    raise GenerationError("המודל סטה מתכנון הכיסוי או מדרגות הקושי")
                compare_to = questions[:i] + ([q for v in variants for q in v["questions"]])
                if config["avoid_history"]:
                    compare_to += prior
                if any(too_similar(q, old) for old in compare_to):
                    raise GenerationError("זוהתה שאלה דומה מדי לשאלה קיימת; לא נשמר מבחן חלקי. אפשר לנסות הקשר חדש")
                q["validation"] = {"status": "static_only", "checks": ["schema", "curriculum", "syntax"],
                                   "warnings": local_warnings + ["קוד שנוצר מחוץ לקטלוג המקומי לא הורץ; נדרשת בדיקה עצמאית של המורה"]}
        if len({fingerprint(q) for q in questions}) != len(questions):
            raise GenerationError("זוהתה שאלה כפולה במבחן")
        minutes = sum(q["estimated_minutes"] for q in questions)
        if minutes > config["duration_minutes"]:
            raise GenerationError(f"משך השאלות המשוער ({minutes} דקות) חורג ממשך המבחן. הפחיתו שאלות או הגדילו משך")
        if minutes < config["duration_minutes"] * .55:
            warnings.append(f"גרסה {label}: זמן הפתרון המשוער הוא {minutes} דקות מתוך {config['duration_minutes']}; אפשר להוסיף שאלות")
        if v_index == 0:
            points = _question_points([q["estimated_minutes"] for q in questions], config["total_points"])
        for i, (q, pts) in enumerate(zip(questions, points)):
            q["id"] = f"{label}{i + 1:02d}"
            q["points"] = pts
            q["fingerprint"] = fingerprint(q)
            for criterion, value in zip(q["rubric"], allocate_points([r["weight"] for r in q["rubric"]], pts)):
                criterion["points"] = value
            if any(r["points"] == 0 for r in q["rubric"]):
                warnings.append(f"{q['id']}: הניקוד הנמוך יצר סעיף מחוון ללא נקודות; מומלץ להגדיל ניקוד")
            warnings.extend(q["validation"]["warnings"])
        variants.append({"label": label, "questions": questions, "estimated_minutes": minutes})
    if config["variants"] == 2:
        warnings.append("גרסאות א/ב תואמות בנושא, בסוג, בקושי ובניקוד. שקילות הקושי היא הערכת מחבר, ללא כיול על ביצועי תלמידים")
    warnings.append("דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה")
    if config["provider"] == "openai":
        warnings.append("הזרע מתעד את הבקשה; ספק המודל אינו מבטיח שחזור זהה. המבחן שנשמר ניתן לפתיחה מחדש בדיוק")
    config_hash = hashlib.sha256(json.dumps(config, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    return {"schema_version": 1, "id": secrets.token_hex(12), "title": config["title"],
            "created_at": datetime.now(timezone.utc).isoformat(), "config": config,
            "variants": variants, "warnings": list(dict.fromkeys(warnings)),
            "quality": {"review_status": "draft", "curriculum_version": curriculum["version"],
                        "source_commit": curriculum.get("source_commit"), "config_hash": config_hash,
                        "blueprint": blueprint, "coverage": config["topics"],
                        "difficulty_distribution": {str(d): sum(q["difficulty"] == d for q in variants[0]["questions"]) for d in range(1, 6)},
                        "originality": "new_authored_families" if local_picks is not None else ("imported_draft" if config["provider"] == "import" else "new_model_draft"),
                        "novelty_scope": "הימנעות מחזרה מקומית לפי משפחה/דמיון; אינה הוכחה למקוריות בעולם"}}
