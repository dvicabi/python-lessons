"""New, independently authored, deterministic practice families.

This module does not read or select questions from the existing sample exams.
Each family has a finite pedagogical structure and seeded data variations;
changing a seed is NOT a claim of unlimited semantic originality.  Reference
programs and assertions are authored together and checked by the trusted runner.
"""

from __future__ import annotations

import copy
import random
import textwrap
from typing import Callable


FAMILIES: list[dict] = []
ALTERNATIVES: dict[str, list[str]] = {}

KIND_RUBRICS = {
    "trace": [
        {"criterion": "הפלט המדויק וסדר השורות", "weight": 40},
        {"criterion": "מעקב נכון אחר מצב המשתנים", "weight": 30},
        {"criterion": "הסבר זרימת הבקרה", "weight": 20},
        {"criterion": "דיוק ברווחים ובסוגי הערכים", "weight": 10},
    ],
    "debug": [
        {"criterion": "איתור מקור השגיאה", "weight": 20},
        {"criterion": "הסבר הכשל ודוגמה הממחישה אותו", "weight": 25},
        {"criterion": "תיקון תקין השומר על החוזה", "weight": 40},
        {"criterion": "בדיקה שהכשל לא חוזר", "weight": 15},
    ],
    "complete": [
        {"criterion": "השלמות נכונות לכל המקומות החסרים", "weight": 50},
        {"criterion": "שילוב ההשלמות בזרימת התוכנית", "weight": 25},
        {"criterion": "טיפול בגבולות ובמקרי קצה", "weight": 15},
        {"criterion": "הסבר תפקיד ההשלמות", "weight": 10},
    ],
    "explain": [
        {"criterion": "נימוק סיבתי מדויק", "weight": 50},
        {"criterion": "הנחות ומקרי קצה", "weight": 20},
        {"criterion": "שימוש נכון במושגים", "weight": 20},
        {"criterion": "הצגה בהירה", "weight": 10},
    ],
    "improve": [
        {"criterion": "שמירת התוצאה והחוזה המקוריים", "weight": 40},
        {"criterion": "שיפור ונימוק הסיבוכיות", "weight": 30},
        {"criterion": "מימוש השיטה המשופרת", "weight": 20},
        {"criterion": "בדיקות שוויון תוצאה ומקרי קצה", "weight": 10},
    ],
    "mcq": [
        {"criterion": "בחירת התשובה הנכונה", "weight": 40},
        {"criterion": "הנמקה התואמת את התנהגות הקוד", "weight": 50},
        {"criterion": "בהירות ההסבר", "weight": 10},
    ],
}


def _clean(text: str) -> str:
    return textwrap.dedent(text).strip() + ("\n" if text.strip() else "")


def family(fid: str, topic: str, concepts: list[str], difficulty: int,
           minutes: int, kinds: tuple[str, ...] = ("write", "trace")):
    """Register only genuinely supported kinds; no generic fake distractors."""
    def register(factory: Callable):
        def build(rng: random.Random, kind: str) -> dict:
            if kind not in kinds:
                raise ValueError(f"Unsupported question kind: {fid}/{kind}")
            item = factory(rng)
            context = item["context"]
            code = _clean(item["code"])
            starter = _clean(item.get("setup", ""))
            prompt = "כתבו תוכנית המקיימת את הדרישות הבאות.\n\n" + context
            answer = item.get("answer", "")
            explanation = item["explanation"]
            if kind == "trace":
                prompt = ("קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. "
                          "נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.\n\n"
                          + item.get("trace_context", "כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד."))
                starter = code
            elif kind == "debug":
                prompt = ("בתוכנית שלפניכם יש תקלה. מצאו אותה, הסבירו כיצד היא משפיעה "
                          "ותקנו את הקוד כך שיקיים את הדרישות.\n\n" + context)
                starter = _clean(item["buggy"])
                explanation = item["bug_explanation"] + "\n\n" + explanation
            elif kind == "complete":
                prompt = "השלימו את המקומות המסומנים ב־... כך שהתוכנית תקיים את הדרישות.\n\n" + context
                starter = _clean(item["incomplete"])
            elif kind == "improve":
                prompt = item["improvement_task"] + "\n\n" + context
                starter = _clean(item["slow_code"])
            elif kind in ("explain", "mcq"):
                prompt = item.get("question", context)
                starter = _clean(item.get("given_code", ""))
            elif kind == "project":
                prompt = "ממשו את המשימה והגישו גם הסבר ובדיקות.\n\n" + context
            # Scoring and teacher edits may mutate the returned question. Never
            # expose shared rubric/alternative lists from module-level defaults.
            return copy.deepcopy({
                "family_id": fid, "topic": topic,
                "concepts": list(dict.fromkeys([topic] + concepts)),
                "kind": kind, "difficulty": difficulty,
                "title": item["title"], "prompt": prompt,
                "starter_code": starter, "solution_code": code,
                "sample_input": item.get("sample_input", ""),
                "expected_stdout": item.get("expected_stdout", answer) if item.get("check_stdout", True) else "",
                "check_stdout": item.get("check_stdout", True),
                "answer": answer, "explanation": explanation,
                "hints": item["hints"], "mistakes": item["mistakes"],
                "alternatives": item.get("alternatives", ALTERNATIVES.get(fid, [])),
                "rubric": KIND_RUBRICS.get(kind, item.get("rubric", [
                    {"criterion": "הבנת הדרישות והקלט", "weight": 20},
                    {"criterion": "פתרון נכון ונימוק השיטה", "weight": 50},
                    {"criterion": "טיפול במקרי קצה ובדיקות", "weight": 20},
                    {"criterion": "בהירות ושמות משתנים", "weight": 10},
                ])),
                "tests": [{"name": name, "code": _clean(test)} for name, test in item.get("tests", [])],
                "estimated_minutes": minutes,
                "choices": item.get("choices", []), "correct_choice": item.get("correct_choice", -1),
            })
        FAMILIES.append({"id": fid, "topic": topic,
                         "concepts": list(dict.fromkeys([topic] + concepts)),
                         "difficulty": difficulty, "minutes": minutes,
                         "kinds": list(kinds), "build": build})
        return build
    return register


@family("output_badge", "output", [], 1, 5)
def output_badge(rng):
    number = rng.randint(10, 90)
    return dict(title="תג כניסה בשלושה חלקים",
        context=f'הציגו בשורה אחת את הטקסט LAB, המספר {number} והטקסט READY, עם הסימן | ביניהם וללא רווחים. בשורה הבאה הציגו GO.',
        code=f'print("LAB", {number}, "READY", sep="|")\nprint("GO")',
        answer=f"LAB|{number}|READY\nGO\n",
        explanation="sep קובע את המפריד בין הפריטים באותה קריאה. כל print מסיים כאן בירידת שורה.",
        hints=["מספר פריטים יכולים להופיע בקריאת print אחת.", "המפריד נבחר באמצעות sep.", "השורה השנייה נוצרת בקריאה נפרדת."],
        mistakes=["הוספת רווחים סביב | משנה את הפלט המבוקש.", "sep אינו מחליף את סוף השורה."],
        tests=[])


@family("output_ribbon", "output", [], 2, 6)
def output_ribbon(rng):
    word = rng.choice(["START", "CHECK", "BUILD"])
    return dict(title="שרשרת הדפסות",
        context=f'הציגו בדיוק {word}>A/B בשורה הראשונה, ובשורה השנייה DONE. השתמשו בשלוש קריאות print בלבד.',
        code=f'print("{word}", end=">")\nprint("A", "B", sep="/")\nprint("DONE")',
        answer=f"{word}>A/B\nDONE\n",
        explanation="הקריאה הראשונה מסתיימת בסימן > ולכן הקריאה הבאה ממשיכה באותה שורה. הקריאה השנייה מסיימת בירידת שורה.",
        hints=["חשבו איזו קריאה צריכה להמשיך באותה שורה.", "end שולט בסיום הקריאה.", "השתמשו ב־sep עבור A ו־B."],
        mistakes=["שימוש ב־sep במקום end אינו מחבר שתי קריאות print.", "ירידת שורה מיותרת בין שתי הקריאות הראשונות."], tests=[])


@family("variables_rotation", "variables", ["output"], 2, 8, ("write", "trace", "debug"))
def variables_rotation(rng):
    a, b, c = rng.sample(range(2, 20), 3)
    setup = f"first = {a}\nsecond = {b}\nthird = {c}"
    return dict(title="החלפת תפקידים במחזור",
        context=f"בתחילה first={a}, second={b}, third={c}. העבירו את ערך third אל first, את ערך first המקורי אל second, ואת ערך second המקורי אל third. השתמשו במשתנה עזר ובהשמות רגילות בלבד, והדפיסו את שלושת הערכים בסדר first, second, third.",
        setup=setup,
        code=setup+"\ntemporary = third\nthird = second\nsecond = first\nfirst = temporary\nprint(first, second, third)",
        buggy=setup+"\nfirst = third\nsecond = first\nthird = second\nprint(first, second, third)",
        answer=f"{c} {a} {b}\n", explanation="שומרים ערך שעומד להידרס, ואז מזיזים את שאר הערכים בסדר שאינו מוחק מידע נחוץ.",
        bug_explanation="לאחר first = third אובד הערך המקורי של first. בהמשך גם second נדרס לפני שנשמר.",
        hints=["אילו ערכים עדיין נחוצים לאחר ההשמה הראשונה?", "שמרו את third לפני שדורסים אותו.", "הזיזו שלישי, שני, ראשון בסדר המתאים."],
        mistakes=["השמה אינה קשר מתמשך בין שני משתנים.", "הדפסת ערכים מקוריים במקום שינוי המשתנים אינה מממשת את ההעברה."],
        tests=[("rotation", f"assert first == {c}\nassert second == {a}\nassert third == {b}")])


@family("variables_snapshot", "variables", ["arithmetic", "output"], 1, 6)
def variables_snapshot(rng):
    start, add, factor = rng.randint(3, 12), rng.randint(2, 8), rng.randint(2, 4)
    new = start * factor
    return dict(title="עותק של ערך משתנה",
        context=f"הגדירו balance={start}, שמרו ב־saved את balance+{add}, הכפילו את balance ב־{factor}, והדפיסו saved ולאחריו balance.",
        code=f"balance = {start}\nsaved = balance + {add}\nbalance = balance * {factor}\nprint(saved, balance)",
        answer=f"{start+add} {new}\n",
        explanation="saved מקבל את תוצאת הביטוי בזמן ההשמה. השינוי המאוחר ב־balance אינו מחשב מחדש את saved.",
        hints=["עקבו אחרי ערך מספרי נפרד לכל משתנה.", "חשבו את saved לפני ההכפלה.", "הדפיסו בסדר המבוקש."],
        mistakes=["הנחה ש־saved משתנה אוטומטית בעקבות balance."],
        tests=[("snapshot", f"assert saved == {start+add}\nassert balance == {new}")])


@family("arithmetic_crates", "arithmetic", ["variables", "output"], 2, 8, ("write", "trace", "debug", "complete"))
def arithmetic_crates(rng):
    total, cap = rng.randint(20, 70), rng.randint(4, 9)
    setup = f"items = {total}\ncapacity = {cap}"
    answer = (total + cap - 1) // cap
    code=setup+"\ncrates = (items + capacity - 1) // capacity\nprint(crates)"
    return dict(title="מארזים ללא תנאי",
        context=f"יש {total} פריטים. בכל מארז מקום ל־{cap} פריטים. חשבו במשתנה crates את מספר המארזים המזערי והדפיסו אותו. הנוסחה צריכה לעבוד גם עבור אפס פריטים, ללא if וללא שימוש בספריות; capacity חיובי.",
        setup=setup, code=code, buggy=setup+"\ncrates = items // capacity\nprint(crates)",
        incomplete=setup+"\ncrates = ...\nprint(crates)", answer=f"{answer}\n",
        explanation="הוספת capacity-1 לפני חלוקה שלמה מעגלת כל מנה חיובית כלפי מעלה ומשאירה 0 עבור אפס פריטים.",
        bug_explanation="חלוקה שלמה לבדה מתעלמת מהפריטים שנותרו אחרי המארזים המלאים.",
        hints=["חלקו תחילה למארזים שלמים.", "צריך מקום גם לשארית שאינה אפס.", "בדקו את הביטוי (items + capacity - 1) // capacity במקרי חלוקה מדויקת."],
        mistakes=["הוספת מארז אחד גם כשאין שארית.", "שימוש ב־/ מחזיר מספר שאינו מספר המארזים השלם."],
        tests=[("crates", f"assert crates == {answer}\nassert ({cap} + {cap} - 1) // {cap} == 1\nassert (0 + {cap} - 1) // {cap} == 0")])


@family("arithmetic_clock", "arithmetic", ["variables", "output"], 3, 10)
def arithmetic_clock(rng):
    hour, minute, duration = rng.randint(20, 23), rng.randint(0, 59), rng.randint(80, 220)
    total = hour*60+minute+duration
    days = total//1440; remaining = total%1440
    return dict(title="משימה שחוצה חצות",
        context=f"משימה מתחילה בשעה {hour}:{minute:02d} ונמשכת {duration} דקות. חשבו elapsed_days, hour, minute עבור זמן הסיום והדפיסו אותם בסדר זה. יום הוא 1,440 דקות. אין להשתמש בתנאים או בספריות.",
        code=f"start_hour = {hour}\nstart_minute = {minute}\nduration = {duration}\ntotal = start_hour * 60 + start_minute + duration\nelapsed_days = total // 1440\nremaining = total % 1440\nhour = remaining // 60\nminute = remaining % 60\nprint(elapsed_days, hour, minute)",
        answer=f"{days} {remaining//60} {remaining%60}\n",
        explanation="ממירים את הכול ליחידה אחת. חלוקה ב־1,440 מחזירה ימים, והשארית מייצגת את הדקות בתוך יום הסיום.",
        hints=["התחילו במספר הדקות מתחילת היום.", "הפרידו ימים שלמים באמצעות //.", "השתמשו ב־% כדי להשאיר דקות בתוך היום והשעה."],
        mistakes=["מודולו 24 על מספר דקות.", "איבוד מספר הימים כאשר מצמצמים לשעה בלבד."],
        tests=[("clock", f"assert elapsed_days == {days}\nassert hour == {remaining//60}\nassert minute == {remaining%60}")])


@family("input_measurements", "input", ["variables", "arithmetic", "output"], 1, 7)
def input_measurements(rng):
    first, second = rng.randint(20, 40), rng.randint(41, 65)
    return dict(title="הפרש בין שתי מדידות",
        context=f"קלטו שני מספרים שלמים, כל אחד בשורה נפרדת, ללא הודעות הנחיה. שמרו ב־difference את המספר השני פחות הראשון והדפיסו אותו. קלט הדוגמה הוא {first} ולאחריו {second}.",
        sample_input=f"{first}\n{second}\n",
        code="first = int(input())\nsecond = int(input())\ndifference = second - first\nprint(difference)",
        answer=f"{second-first}\n",
        explanation="input מחזירה טקסט. int ממירה כל שורה למספר לפני החיסור.",
        hints=["נדרשות שתי קריאות input.", "המירו כל ערך למספר שלם.", "הקפידו על סדר החיסור."],
        mistakes=["חיסור מחרוזות ללא המרה.", "הוספת הודעות לקלט משנה את הפלט המבוקש."],
        tests=[("difference", f"assert difference == {second-first}")])


@family("input_shipping", "input", ["variables", "arithmetic", "output"], 2, 9)
def input_shipping(rng):
    count, price, fee = rng.randint(3, 8), rng.randint(12, 30), rng.randint(5, 15)
    return dict(title="חישוב מחיר הזמנה",
        context=f"קלטו לפי הסדר כמות, מחיר לפריט ודמי משלוח, כולם שלמים ולא שליליים ובשורות נפרדות. חישבו total = כמות כפול מחיר ועוד דמי משלוח, והדפיסו אותו. קלט הדוגמה: {count}, {price}, {fee}. אין להדפיס הנחיות קלט.",
        sample_input=f"{count}\n{price}\n{fee}\n",
        code="quantity = int(input())\nunit_price = int(input())\nshipping = int(input())\ntotal = quantity * unit_price + shipping\nprint(total)",
        answer=f"{count*price+fee}\n", explanation="דמי משלוח מתווספים פעם אחת להזמנה כולה, אחרי כפל הכמות במחיר לפריט.",
        hints=["איזה חלק מחושב לכל פריט?", "איזה חלק מחושב פעם אחת?", "הפרידו קלט, חישוב ופלט."],
        mistakes=["הכפלת דמי המשלוח בכמות.", "חיבור מחרוזות במקום חישוב מספרי."],
        tests=[("order_total", f"assert total == {count*price+fee}")])


@family("conditions_overlap", "conditions", ["variables", "arithmetic", "output"], 3, 12, ("write", "trace", "debug"))
def conditions_overlap(rng):
    a=rng.randint(1,5); b=a+rng.randint(3,7); c=rng.randint(3,10); d=c+rng.randint(2,5)
    left = a if a>c else c; right=b if b<d else d; overlap=right-left if right>left else 0
    setup=f"start_a = {a}\nend_a = {b}\nstart_b = {c}\nend_b = {d}"
    core="\nleft = start_a\nif start_b > left:\n    left = start_b\nright = end_a\nif end_b < right:\n    right = end_b\noverlap = 0\nif right > left:\n    overlap = right - left\nprint(overlap)"
    return dict(title="משך שימוש משותף",
        context=f"שני חדרים תפוסים בחלונות הזמן [{a},{b}) ו־[{c},{d}). חשבו overlap, משך הזמן שבו שניהם תפוסים. קצה ימני אינו כלול; אם החלונות רק נוגעים או נפרדים, התוצאה 0. אין להשתמש ב־min או max.",
        setup=setup, code=setup+core,
        buggy=setup+core.replace("if right > left:\n    overlap = right - left", "overlap = right - left"),
        answer=f"{overlap}\n", explanation="החלק המשותף מתחיל במאוחר מבין זמני ההתחלה ומסתיים במוקדם מבין זמני הסיום. משך שלילי מומר לאפס.",
        bug_explanation="לחלונות נפרדים right-left שלילי. חישוב ללא התנאי אינו מייצג משך זמן תקף.",
        hints=["מתי שני החדרים כבר התחילו להיות תפוסים?", "מתי אחד מהם כבר התפנה?", "בדקו אם הסיום נמצא אחרי ההתחלה המשותפת."],
        mistakes=["ספירת שעה נוספת עבור קצה ימני שאינו כלול.", "הנחה שהחלון הראשון תמיד מתחיל מוקדם יותר."],
        tests=[("overlap", f"assert overlap == {overlap}\nassert overlap >= 0")])


@family("conditions_priority", "conditions", ["variables", "output"], 2, 9, ("write", "trace", "debug"))
def conditions_priority(rng):
    temperature, battery = rng.randint(55,85), rng.randint(10,45)
    result="STOP" if temperature>=75 else ("CHARGE" if battery<20 else "RUN")
    setup=f"temperature = {temperature}\nbattery = {battery}"
    code=setup+'\nif temperature >= 75:\n    status = "STOP"\nelif battery < 20:\n    status = "CHARGE"\nelse:\n    status = "RUN"\nprint(status)'
    return dict(title="עדיפות בהתראות",
        context=f"בקר נמדד ב־temperature={temperature}, battery={battery}. אם הטמפרטורה לפחות 75, status חייב להיות STOP גם אם הסוללה נמוכה. אחרת, סוללה מתחת ל־20 נותנת CHARGE, וביתר המקרים RUN. הדפיסו status.",
        setup=setup, code=code,
        buggy=setup+'\nstatus = "RUN"\nif temperature >= 75:\n    status = "STOP"\nif battery < 20:\n    status = "CHARGE"\nprint(status)',
        answer=result+"\n", explanation="שרשרת if/elif/else מבטיחה החלטה אחת. הבדיקה בעדיפות הגבוהה נמצאת ראשונה.",
        bug_explanation="שני תנאי if בלתי תלויים מאפשרים להתראת סוללה לדרוס STOP כאשר שתי ההתראות מתקיימות.",
        hints=["איזה מצב גובר על כל האחרים?", "לאחר החלטת STOP אין לבדוק חלופה בעדיפות נמוכה יותר.", "בדקו גם שוויון לספים."],
        mistakes=["כתיבת > במקום >= עבור 75.", "שני if נפרדים ללא שמירה על העדיפות."],
        tests=[("priority", f"assert status == {result!r}")])


@family("conditions_exactly_one", "conditions", ["variables", "output"], 4, 15)
def conditions_exactly_one(rng):
    a, b, c = [rng.choice([True,False]) for _ in range(3)]
    result=(a+b+c)==1
    return dict(title="אישור יחיד מתוך שלושה",
        context=f"נתונים שלושה דגלים: manager={a}, tutor={b}, coordinator={c}. allowed יהיה True אם בדיוק דגל אחד True, ו־False אחרת. השתמשו ב־and, or, not בלבד, ללא חיבור בוליאנים וללא ספירה. הדפיסו allowed.",
        code=f"manager = {a}\ntutor = {b}\ncoordinator = {c}\nallowed = (manager and not tutor and not coordinator) or (tutor and not manager and not coordinator) or (coordinator and not manager and not tutor)\nprint(allowed)",
        answer=f"{result}\n", explanation="מפרטים שלושה מצבים זרים: כל פעם דגל אחר הוא היחיד שדולק. חיבור המצבים ב־or מכסה בדיוק אישור יחיד.",
        hints=["פרטו איזה דגל יכול להיות היחיד.", "בכל מצב שני הדגלים האחרים חייבים להיות False.", "חברו את שלושת המצבים ב־or."],
        mistakes=["or פשוט בודק לפחות דגל אחד, לא בדיוק אחד.", "שרשרת השוואות אינה XOR של שלושה ערכים."],
        tests=[("exactly_one", f"assert allowed is {result}")])


@family("while_charging", "while", ["conditions", "variables", "arithmetic", "output"], 2, 10, ("write", "trace", "complete"))
def while_charging(rng):
    initial, step, target=rng.randint(3,15),rng.randint(3,8),rng.randint(35,60)
    rounds=(target-initial+step-1)//step; final=initial+rounds*step
    setup=f"level = {initial}\nstep = {step}\ntarget = {target}\nrounds = 0"
    code=setup+"\nwhile level < target:\n    level = level + step\n    rounds = rounds + 1\nprint(rounds, level)"
    return dict(title="טעינה עד יעד",
        context=f"רמת הטעינה מתחילה ב־{initial}, וכל סבב מוסיף {step}. המשיכו עד שהרמה לפחות {target}. שמרו את מספר הסבבים ב־rounds והדפיסו rounds ו־level. אין להפחית את הסבב האחרון גם אם חורגים מהיעד.",
        setup=setup,code=code,incomplete=code.replace("while level < target:","while ...:").replace("rounds = rounds + 1","rounds = ..."),
        answer=f"{rounds} {final}\n", explanation="התנאי נבדק לפני כל סבב. כל סבב מגדיל גם את הרמה וגם את המונה; step חיובי ולכן הלולאה מסתיימת.",
        hints=["מה צריך להיות נכון כדי לבצע עוד סבב?", "אתחלו מונה לפני הלולאה.", "עקבו אחרי הערך הראשון שעומד ביעד."],
        mistakes=["שימוש ב־<= מוסיף סבב מיותר כאשר מגיעים בדיוק ליעד.", "שכחת עדכון level יוצרת לולאה שאינה מסתיימת."],
        tests=[("charging",f"assert rounds == {rounds}\nassert level == {final}\nassert level >= target\nassert level - step < target")])


@family("while_batch_checksum", "while", ["conditions", "variables", "arithmetic", "output"], 3, 12)
def while_batch_checksum(rng):
    number=rng.randint(1010,9899)
    digits=[int(x) for x in str(number)]; count=len([x for x in digits if x%2==0])
    return dict(title="ספרות זוגיות במזהה",
        context=f"נתון מזהה שלם וחיובי number={number}. ספרו ב־count כמה מספרותיו זוגיות, כולל הספרה 0. השתמשו בחילוק שלם ובשארית, ללא המרה למחרוזת וללא רשימה. בסיום הדפיסו count.",
        code=f"number = {number}\nremaining = number\ncount = 0\nwhile remaining > 0:\n    digit = remaining % 10\n    if digit % 2 == 0:\n        count = count + 1\n    remaining = remaining // 10\nprint(count)",
        answer=f"{count}\n", explanation="שארית בחלוקה ל־10 חושפת את ספרת האחדות; חלוקה שלמה ב־10 מסירה אותה. בודקים את הזוגיות של הספרה עצמה.",
        hints=["כיצד מקבלים ספרה אחת בלי מחרוזות?", "הפרידו בין בדיקת הזוגיות לבין הסרת הספרה.", "המספר המקורי נשמר, והעבודה נעשית על remaining."],
        mistakes=["בדיקת זוגיות number המקורי שאינו משתנה בכל סיבוב, במקום הספרה הנוכחית או remaining המשתנה.", "אי־ספירה של אפס כספרה זוגית."],
        tests=[("digits",f"assert number == {number}\nassert remaining == 0\nassert count == {count}")])


@family("for_selective_total", "for", ["conditions", "arithmetic", "variables", "output"], 2, 10, ("write", "trace", "debug"))
def for_selective_total(rng):
    upper, divisor=rng.randint(10,22),rng.randint(3,5)
    expected=sum(n for n in range(1,upper+1) if n%divisor==1)
    setup=f"limit = {upper}\ndivisor = {divisor}\ntotal = 0"
    code=setup+"\nfor value in range(1, limit + 1):\n    if value % divisor == 1:\n        total = total + value\nprint(total)"
    return dict(title="סכימת תחנות נבחרות",
        context=f"מספרי התחנות הם 1 עד {upper}, כולל שני הקצוות. הוסיפו ל־total רק מספרים שנותנים שארית 1 בחלוקה ב־{divisor}. השתמשו ב־for ותנאי, ללא sum וללא רשימה, והדפיסו total.",
        setup=setup,code=code,buggy=code.replace("total = total + value","total = total + 1"),answer=f"{expected}\n",
        explanation="התנאי בוחר תחנות, והצבירה מוסיפה את מספר התחנה. הערך limit+1 נדרש כי סוף range אינו כלול.",
        bug_explanation="הקוד השגוי סופר תחנות מתאימות במקום לסכם את מספריהן.",
        hints=["האם נדרש מונה או סכום?", "הסינון מתבצע בתוך הלולאה.", "בדקו שסוף range כולל את התחנה האחרונה."],
        mistakes=["הגדלת total ב־1 במקום ב־value.", "החסרת הקצה העליון."],
        tests=[("selected_total",f"assert total == {expected}")])


@family("for_alternating_cost", "for", ["conditions", "arithmetic", "variables", "output"], 3, 12)
def for_alternating_cost(rng):
    length=rng.randint(5,10); odd=rng.randint(3,7); even=rng.randint(8,12)
    total=((length+1)//2)*odd+(length//2)*even
    return dict(title="תמחור מתחלף לפי מיקום",
        context=f"בפס ייצור יש {length} עמדות הממוספרות מ־1. עמדה במיקום אי־זוגי עולה {odd}, ועמדה במיקום זוגי עולה {even}. חשבו total באמצעות for ו־if, והדפיסו אותו.",
        code=f"length = {length}\ntotal = 0\nfor position in range(1, length + 1):\n    if position % 2 == 1:\n        total = total + {odd}\n    else:\n        total = total + {even}\nprint(total)",
        answer=f"{total}\n", explanation="זוגיות המיקום קובעת את המחיר. המיקום מתחיל ב־1, ולכן העמדה הראשונה משתמשת במחיר האי־זוגי.",
        hints=["המספור מתחיל ב־1 ולא ב־0.", "השארית בחלוקה ל־2 מבחינה בין שני המצבים.", "הוסיפו בדיוק מחיר אחד בכל סיבוב."],
        mistakes=["זוגיות של total במקום של המיקום.", "שני תנאי if לא משלימים שעלולים להחסיר או להכפיל עלות."],
        tests=[("alternating",f"assert total == {total}")])


@family("strings_splice", "strings", ["variables", "output"], 2, 9)
def strings_splice(rng):
    text=rng.choice(["PLAN-OLD-READY","TASK-OLD-OPEN","SLOT-OLD-FREE"]); insert=rng.choice(["NEW","LIVE","TEST"])
    expected=text[:5]+insert+text[8:]
    return dict(title="החלפת מקטע לפי גבולות",
        context=f"נתונה המחרוזת text={text!r}. החליפו רק את התווים במיקומים 5 עד 7 (כולל) בטקסט {insert!r}, באמצעות חיתוכים וחיבור. שמרו ב־updated והדפיסו אותו. אין להשתמש ב־replace; האינדקסים מתחילים ב־0.",
        code=f"text = {text!r}\nupdated = text[:5] + {insert!r} + text[8:]\nprint(updated)", answer=expected+"\n",
        explanation="קצה ימני בחיתוך אינו כלול. לכן הקידומת מסתיימת לפני 5, והסיומת מתחילה ב־8.",
        hints=["פרקו לקידומת, חלק חדש וסיומת.", "איזה אינדקס הוא הראשון שיש לשמור אחרי המקטע?", "המחרוזת המקורית אינה משתנה במקום."],
        mistakes=["התחלת הסיומת ב־7 משאירה תו שהיה צריך להימחק.", "ניסיון להשמות לתו במחרוזת."],
        tests=[("splice",f"assert updated == {expected!r}\nassert text == {text!r}")])


@family("strings_word_edges", "strings", ["for", "conditions", "variables", "output"], 3, 12)
def strings_word_edges(rng):
    word=rng.choice(["telescope","engineering","notebook","controller"])
    expected="".join(word[i] for i in range(len(word)) if i==0 or i==len(word)-1 or i%3==0)
    return dict(title="תווים בקצוות ובמרווחים",
        context=f"נתונה word={word!r}. בנו result הכוללת את התו הראשון, האחרון וכל תו שאינדקסו מתחלק ב־3. סדר התווים נשמר, וכל מיקום נכלל פעם אחת בלבד. השתמשו בלולאה, בתנאי ובחיבור מחרוזות, ללא רשימות. הדפיסו result.",
        code=f"word = {word!r}\nresult = \"\"\nfor index in range(len(word)):\n    if index == 0 or index == len(word) - 1 or index % 3 == 0:\n        result = result + word[index]\nprint(result)",
        answer=expected+"\n", explanation="תנאי משולב אחד מבטיח שמיקום שעונה לכמה כללים נוסף פעם אחת. הסריקה משמאל לימין שומרת סדר.",
        hints=["לכל מיקום צריכה להיות החלטה אחת.", "התנאים מתחברים ב־or.", "הוסיפו תו רק אחרי בדיקת כל התנאים יחד."],
        mistakes=["שלושה if נפרדים עלולים לשכפל תווים.", "שימוש ב־len(word) כאינדקס אחרון."],
        tests=[("selected_chars",f"assert result == {expected!r}")])


@family("lists_crossings", "lists", ["for", "conditions", "arithmetic", "variables", "output"], 3, 14)
def lists_crossings(rng):
    limit=rng.randint(8,15); values=[limit+rng.randint(-4,4) for _ in range(8)]
    expected=sum(values[i-1]<limit<=values[i] for i in range(1,len(values)))
    return dict(title="חציות של סף כלפי מעלה",
        context=f"נתונה readings={values} וסף threshold={limit}. ספרו ב־crossings מעברים בין שני איברים עוקבים שבהם הקודם קטן מהסף והנוכחי לפחות הסף. אין לספור ירידות, ואין לשנות את readings. רשימה קצרה משני איברים צריכה לתת 0. הדפיסו crossings.",
        code=f"readings = {values!r}\nthreshold = {limit}\ncrossings = 0\nfor index in range(1, len(readings)):\n    if readings[index - 1] < threshold and readings[index] >= threshold:\n        crossings = crossings + 1\nprint(crossings)",
        answer=f"{expected}\n", explanation="הסריקה מתחילה באינדקס 1, כך שלכל איבר יש קודמו. הגבול כולל את הסף רק בצד הנוכחי.",
        hints=["חציה תלויה בזוג סמוך, לא באיבר יחיד.", "התחילו מהאיבר השני.", "רצף של איברים מעל הסף אינו כמה חציות."],
        mistakes=["ספירת כל קריאה מעל הסף.", "כלילת מעבר מהסף אל מעליו למרות שלא התחיל מתחתיו."],
        tests=[("crossings",f"assert crossings == {expected}\nassert readings == {values!r}")])


@family("lists_partition_copy", "lists", ["for", "conditions", "variables", "output"], 3, 14, ("write", "trace", "complete"))
def lists_partition_copy(rng):
    values=[rng.randint(-5,7) for _ in range(7)]; expected=[v for v in values if v<0]+[v for v in values if v>=0]
    setup=f"values = {values!r}\nresult = []"
    code=setup+"\nfor value in values:\n    if value < 0:\n        result.append(value)\nfor value in values:\n    if value >= 0:\n        result.append(value)\nprint(result)"
    return dict(title="חלוקה יציבה לשתי קבוצות",
        context=f"נתונה values={values}. בנו רשימה חדשה result שבה כל השליליים קודמים לכל האיברים שאינם שליליים. הסדר בתוך כל קבוצה נשמר; אין למיין ואין לשנות values. הדפיסו result.",
        setup=setup,code=code,incomplete=code.replace("if value < 0:","if ...:").replace("if value >= 0:","if ...:"),
        answer=f"{expected!r}\n", explanation="שתי סריקות שומרות את הסדר היחסי בלי מיון. אפס שייך לקבוצה השנייה.",
        hints=["אפשר לסרוק אותה רשימה יותר מפעם אחת.", "במעבר הראשון אספו שליליים.", "במעבר השני אספו את כל השאר."],
        mistakes=["מיון משנה את הסדר בתוך הקבוצות.", "השמטת אפס או הוספתו לשתי קבוצות."],
        tests=[("stable_partition",f"assert result == {expected!r}\nassert values == {values!r}\nassert result is not values")])


@family("nested_coordinate_pairs", "nested_loops", ["for", "conditions", "arithmetic", "variables", "output"], 3, 15)
def nested_coordinate_pairs(rng):
    width,height,gap=rng.randint(3,6),rng.randint(3,6),rng.randint(1,3)
    expected=sum(row+gap<column for row in range(height) for column in range(width))
    return dict(title="ספירת מיקומים ברשת",
        context=f"ברשת {height} שורות ו־{width} עמודות, האינדקסים מתחילים ב־0. ספרו במשתנה count את הזוגות (row,column) שעבורם column גדול ממש מ־row+{gap}. אין לבנות מטריצה או רשימה; השתמשו בשתי לולאות for והדפיסו count.",
        code=f"height = {height}\nwidth = {width}\ncount = 0\nfor row in range(height):\n    for column in range(width):\n        if column > row + {gap}:\n            count = count + 1\nprint(count)",
        answer=f"{expected}\n", explanation="כל צמד אינדקסים נבדק פעם אחת. המונה מאותחל לפני שתי הלולאות ולא מחדש לכל שורה.",
        hints=["כל שורה צריכה לעבור על כל העמודות.", "בדקו את אי־השוויון רק כאשר שני האינדקסים ידועים.", "המונה משותף לכל השורות."],
        mistakes=["אתחול count בתוך הלולאה החיצונית.", "שימוש ב־>= במקום >."],
        tests=[("grid_count", f"assert count == {expected}")])


@family("nested_triangle_signal", "nested_loops", ["for", "conditions", "arithmetic", "variables", "output"], 4, 17)
def nested_triangle_signal(rng):
    size=rng.randint(4,7)
    expected=sum(row-column for row in range(1,size+1) for column in range(1,row+1) if (row+column)%2==0)
    return dict(title="צבירה במשולש אינדקסים",
        context=f"עבור row מ־1 עד {size}, עברו על column מ־1 עד row. רק כאשר row+column זוגי, הוסיפו ל־signal את row-column. אין להשתמש ברשימות. הדפיסו signal לאחר סיום כל הלולאות.",
        code=f"size = {size}\nsignal = 0\nfor row in range(1, size + 1):\n    for column in range(1, row + 1):\n        if (row + column) % 2 == 0:\n            signal = signal + row - column\nprint(signal)",
        answer=f"{expected}\n", explanation="גבול הלולאה הפנימית תלוי בשורה. הצבירה נעשית רק לאחר סינון בזוגיות סכום האינדקסים.",
        hints=["כתבו תחילה את תחום row.", "מספר העמודות בכל שורה משתנה.", "אל תחליפו בין זוגיות סכום לזוגיות הפרש בלי לבדוק את המשמעות."],
        mistakes=["לולאה פנימית קבועה עד size משנה את אזור הסריקה.", "הדפסה בתוך הלולאה מוסיפה פלט ביניים."],
        tests=[("triangular_signal",f"assert signal == {expected}")])


@family("functions_capped_transfer", "functions", ["conditions", "arithmetic", "variables", "output"], 2, 14, ("write", "trace", "debug"))
def functions_capped_transfer(rng):
    amount,limit=rng.randint(5,25),rng.randint(10,20)
    expected=min(amount,limit)
    code=f"def approved_amount(requested, remaining):\n    if requested < 0 or remaining < 0:\n        return 0\n    if requested <= remaining:\n        return requested\n    return remaining\n\nresult = approved_amount({amount}, {limit})\nprint(result)"
    return dict(title="כמות מאושרת במסגרת יתרה",
        context=f"כתבו approved_amount(requested, remaining) שמחזירה את הכמות המרבית שאפשר לאשר מתוך הבקשה בלי לעבור את היתרה. אם אחד הפרמטרים שלילי, החזירו 0. אין להדפיס מתוך הפונקציה. לאחר ההגדרה שמרו ב־result את הקריאה עם {amount}, {limit} והדפיסו result.",
        code=code,buggy=code.replace("return remaining","return requested"),answer=f"{expected}\n",
        explanation="בודקים קלט שלילי תחילה, ואז מבחינים בין בקשה שנכנסת ביתרה לבין בקשה שחייבים להגביל.",
        bug_explanation="כאשר הבקשה גדולה מהיתרה, החזרת requested מאפשרת חריגה מהמסגרת.",
        hints=["הפרידו את מקרה הקלט השלילי.", "מה מחזירים כאשר הבקשה קטנה מהיתרה?", "return מחזיר ערך לקורא; print אינו תחליף."],
        mistakes=["הדפסת התוצאה במקום החזרתה.", "טיפול בשוויון כאילו הבקשה אינה מותרת."],
        tests=[("ordinary",f"assert result == {expected}\nassert approved_amount(6, 10) == 6"),
               ("boundaries","assert approved_amount(10, 10) == 10\nassert approved_amount(0, 5) == 0\nassert approved_amount(5, 0) == 0\nassert approved_amount(-1, 7) == 0\nassert approved_amount(2, -3) == 0")])


@family("functions_alarm_streak", "functions", ["lists", "for", "conditions", "arithmetic", "variables", "output"], 4, 22)
def functions_alarm_streak(rng):
    threshold=rng.randint(5,10); values=[threshold+rng.randint(-2,3) for _ in range(8)]
    longest=run=0
    for value in values:
        run=run+1 if value>=threshold else 0; longest=max(longest,run)
    code=f"def longest_alert(readings, threshold):\n    longest = 0\n    current = 0\n    for value in readings:\n        if value >= threshold:\n            current = current + 1\n            if current > longest:\n                longest = current\n        else:\n            current = 0\n    return longest\n\nreadings = {values!r}\nresult = longest_alert(readings, {threshold})\nprint(result)"
    return dict(title="רצף התראות ממושך",
        context=f"כתבו longest_alert(readings, threshold) המחזירה את אורך הרצף הרציף הארוך ביותר של ערכים שלפחות threshold. רשימה ריקה מחזירה 0. אין לשנות את הרשימה או להשתמש ב־max. חשבו result עבור readings={values}, threshold={threshold}, והדפיסו אותו.",
        code=code,answer=f"{longest}\n",
        explanation="current מתאר רק את הרצף שמסתיים במיקום הנוכחי. longest שומר את השיא בכל הקידומת שכבר נסרקה.",
        hints=["נדרשים שני מונים בעלי תפקידים שונים.", "ערך נמוך מהסף מאפס רק את הרצף הנוכחי.", "עדכנו את השיא בזמן הארכת רצף."],
        mistakes=["עדכון השיא רק לאחר סיום רצף מפספס רצף שמגיע לסוף.", "ספירת כל הערכים המתאימים בלי דרישת רציפות."],
        tests=[("example",f"assert result == {longest}\nassert readings == {values!r}"),
               ("edge_cases","assert longest_alert([], 4) == 0\nassert longest_alert([4, 4, 4], 4) == 3\nassert longest_alert([2, 3], 4) == 0\nassert longest_alert([4, 1, 4, 4], 4) == 2")])


@family("recursion_step_routes", "recursion", ["functions", "conditions", "arithmetic", "output"], 3, 20)
def recursion_step_routes(rng):
    target=rng.randint(6,11)
    def ways(n):
        return int(n==0) if n<=0 else ways(n-2)+ways(n-3)
    result=ways(target)
    return dict(title="מסלולים בצעדים של שתיים ושלוש",
        context=f"כתבו פונקציה רקורסיבית count_routes(distance) המחזירה את מספר סדרות הצעדים המסודרות שסכומן distance, כאשר כל צעד הוא 2 או 3. סדר שונה נחשב מסלול שונה. עבור 0 קיים מסלול ריק יחיד; עבור מרחק שלילי אין מסלולים. ללא לולאות. הדפיסו result עבור distance={target}.",
        code=f"def count_routes(distance):\n    if distance == 0:\n        return 1\n    if distance < 0:\n        return 0\n    return count_routes(distance - 2) + count_routes(distance - 3)\n\nresult = count_routes({target})\nprint(result)",
        answer=f"{result}\n", explanation="כל מסלול מתחיל ב־2 או ב־3. אלה קבוצות זרות, ולכן מחברים את מספרי המסלולים שנותרו לאחר בחירת הצעד הראשון. זו רקורסיה נאיבית עם עבודה חוזרת, לא פתרון יעיל למרחקים גדולים.",
        hints=["מתי המרחק הושלם בדיוק?", "מה משמעות מרחק שנותר שלילי?", "פצלו לפי הצעד הראשון, לא לפי מיקום הצעד האחרון ברשימה."],
        mistakes=["החזרת 0 עבור distance=0 מוחקת את כל המסלולים התקפים.", "הנחה שהרקורסיה ליניארית למרות שני ענפים."],
        alternatives=["אם נלמדו רשימות ולולאות, אפשר לחשב טבלת תוצאות מהמרחק 0 כלפי מעלה וכך להימנע מעבודה חוזרת."],
        tests=[("example",f"assert result == {result}"), ("bases","assert count_routes(0) == 1\nassert count_routes(-1) == 0\nassert count_routes(1) == 0\nassert count_routes(2) == 1\nassert count_routes(5) == 2\nassert count_routes(6) == 2")])


@family("recursion_palindrome_interval", "recursion", ["functions", "strings", "conditions", "arithmetic", "output"], 4, 22)
def recursion_palindrome_interval(rng):
    text=rng.choice(["abccba","level","radarx","aabbaa","nursesrun","abcda"])
    result=text==text[::-1]
    return dict(title="בדיקת סימטריה באמצעות גבולות",
        context=f"כתבו is_mirror(text, left, right) הבודקת רקורסיבית אם המקטע הסגור [left,right] סימטרי. כאשר left>=right התוצאה True. אין ליצור חיתוכים, ואין להשתמש בלולאות. הנתונים הם text={text!r}; בדקו את כל המחרוזת ושמרו והדפיסו result. הטקסט מורכב מתווים פשוטים, והבדיקה רגישה לאותיות.",
        code=f"def is_mirror(text, left, right):\n    if left >= right:\n        return True\n    if text[left] != text[right]:\n        return False\n    return is_mirror(text, left + 1, right - 1)\n\ntext = {text!r}\nresult = is_mirror(text, 0, len(text) - 1)\nprint(result)",
        answer=f"{result}\n",explanation="בכל קריאה בודקים את שני הקצוות ומצמצמים את התחום. תנאי הבסיס מופיע לפני הגישה לאינדקסים, ולכן גם טקסט ריק מטופל. הזמן O(n), ומחסנית הקריאות O(n).",
        hints=["טווח ריק או תו יחיד כבר סימטריים.", "אי־התאמה בקצוות מאפשרת תשובה מיידית.", "הזיזו את שני הגבולות פנימה."],
        mistakes=["בדיקת text[left] לפני תנאי הבסיס נכשלת בריק.", "חיתוכים בכל קריאה מוסיפים הקצאות שאינן נדרשות."],
        tests=[("example",f"assert result is {result}"),("boundaries","assert is_mirror('', 0, -1) is True\nassert is_mirror('x', 0, 0) is True\nassert is_mirror('ab', 0, 1) is False\nassert is_mirror('xabax', 1, 3) is True")])


@family("tuples_record_unpack", "tuples", ["variables", "arithmetic", "output"], 2, 10)
def tuples_record_unpack(rng):
    tag=rng.choice(["North","South","East"]); arrived=rng.randint(12,25); departed=rng.randint(2,10)
    record=(tag,arrived,departed)
    return dict(title="פענוח רשומת תחנה",
        context=f"נתונה הרשומה record={record!r}, בסדר שם תחנה, נכנסים, יוצאים. פרקו אותה בהשמה אחת למשתנים name, incoming, outgoing; חשבו net והדפיסו name ו־net. אין לשנות את הרשומה.",
        code=f"record = {record!r}\nname, incoming, outgoing = record\nnet = incoming - outgoing\nprint(name, net)",answer=f"{tag} {arrived-departed}\n",
        explanation="פירוק tuple מצמיד כל פריט למשתנה באותו מיקום. מספר המשתנים חייב להתאים לאורך הרשומה.",
        hints=["הסדר ברשומה הוא חלק מהחוזה.", "השמה אחת יכולה לפרק את שלושת הפריטים.", "יתרה היא נכנסים פחות יוצאים."],
        mistakes=["היפוך סדר נכנסים ויוצאים.", "ניסיון לשנות record[1] אף ש־tuple אינו ניתן לשינוי."],
        tests=[("unpacking",f"assert name == {tag!r}\nassert net == {arrived-departed}\nassert record == {record!r}")])


@family("dicts_reconcile", "dicts", ["functions", "for", "conditions", "arithmetic", "output"], 3, 18)
def dicts_reconcile(rng):
    stock={"pens":rng.randint(3,7),"pads":rng.randint(1,4)}; delivery={"pens":rng.randint(2,5),"clips":rng.randint(6,12)}
    expected=stock.copy()
    for key,value in delivery.items(): expected[key]=expected.get(key,0)+value
    return dict(title="איחוד כמויות בלי שינוי המקור",
        context=f"כתבו combine_stock(current, incoming) שמחזירה מילון חדש המכיל את כל המוצרים וסכום הכמויות עבור מוצר המופיע בשני המילונים. אין לשנות אף קלט. כל הכמויות שלמות ולא שליליות. current={stock!r}, incoming={delivery!r}. שמרו result והדפיסו אותו.",
        code=f"def combine_stock(current, incoming):\n    result = current.copy()\n    for product in incoming:\n        if product in result:\n            result[product] = result[product] + incoming[product]\n        else:\n            result[product] = incoming[product]\n    return result\n\ncurrent = {stock!r}\nincoming = {delivery!r}\nresult = combine_stock(current, incoming)\nprint(result)",answer=f"{expected!r}\n",
        explanation="העתקה מפרידה את מילון התוצאה מהמקור. מוצר קיים מצריך חיבור, ומוצר חדש מצריך הכנסה. הערכים מספריים, ולכן העתקה רדודה מספיקה כאן.",
        hints=["אל תתחילו ב־result = current.", "בדקו אם המפתח כבר קיים.", "בדקו גם שני מילונים ריקים."],
        mistakes=["update דורסת כמויות במקום לחבר.", "שינוי מילון המקור כאשר החוזה מבטיח תוצאה חדשה."],
        tests=[("example",f"assert result == {expected!r}\nassert current == {stock!r}\nassert incoming == {delivery!r}\nassert result is not current"),
               ("empty_and_overlap","assert combine_stock({}, {}) == {}\nassert combine_stock({'x': 0}, {'x': 2}) == {'x': 2}\nassert combine_stock({}, {'a': 3}) == {'a': 3}")])


@family("sets_exact_participation", "sets", ["builtins", "lists", "output"], 3, 13)
def sets_exact_participation(rng):
    base=rng.randint(1,20)
    a={base,base+1,base+3}; b={base+1,base+2,base+3}; c={base+3,base+4}
    expected=sorted((a^b)-c)
    return dict(title="משתתפים בסדנה אחת בלבד",
        context=f"A={sorted(a)}, B={sorted(b)}, C={sorted(c)} הם מזהי משתתפים בשלוש סדנאות. בנו קבוצות a,b,c. חשבו את מי שהשתתף בדיוק באחת מבין A ו־B, ובכלל לא ב־C. שמרו את הקבוצה ב־eligible והדפיסו sorted(eligible).",
        code=f"a = {a!r}\nb = {b!r}\nc = {c!r}\neligible = (a ^ b) - c\nprint(sorted(eligible))",answer=f"{expected!r}\n",
        explanation="הפרש סימטרי ^ שומר חברים שנמצאים בדיוק באחת משתי קבוצות. חיסור C מסיר משתתפים מהסדנה השלישית. המיון נועד לפלט עקבי בלבד.",
        hints=["איחוד כולל גם חברים משותפים.", "חפשו פעולה שמסירה את החיתוך משני הצדדים.", "הדרישה לגבי C מיושמת לאחר בחירת משתתפי A ו־B."],
        mistakes=["שימוש ב־| כולל משתתפים בשתי הסדנאות.", "סדר ההדפסה של קבוצה אינו חוזה יציב."],
        tests=[("membership",f"assert eligible == set({expected!r})\nassert sorted(eligible) == {expected!r}")])


@family("comprehensions_distance_filter", "comprehensions", ["lists", "arithmetic", "conditions", "output"], 2, 12)
def comprehensions_distance_filter(rng):
    values=[rng.randint(-6,6) for _ in range(7)]; limit=rng.randint(1,3)
    expected=[x*x for x in values if x < -limit or x > limit]
    return dict(title="מרחקים מחוץ לאזור המרכזי",
        context=f"נתונה values={values}. באמצעות list comprehension יחיד, בנו squares המכילה את ריבועי הערכים שנמצאים מחוץ לטווח הסגור [{-limit},{limit}]. סדר ההופעה נשמר; אין לשנות values. הדפיסו squares.",
        code=f"values = {values!r}\nsquares = [value * value for value in values if value < {-limit} or value > {limit}]\nprint(squares)",answer=f"{expected!r}\n",
        explanation="הסינון מתייחס לערך המקורי, והביטוי שבתחילת comprehension מחשב את הערך החדש.",
        hints=["כתבו קודם את כלל הסינון.", "מחוץ לטווח פירושו קטן מהגבול התחתון או גדול מהעליון.", "הריבוע נמצא לפני for."],
        mistakes=["and בין שני תנאים שאינם יכולים להתקיים יחד.", "כלילת קצות הטווח למרות שהוא סגור."],
        tests=[("filtered_squares",f"assert squares == {expected!r}\nassert values == {values!r}")])


@family("lambda_rank_records", "lambda", ["functions", "builtins", "tuples", "lists", "output"], 3, 15)
def lambda_rank_records(rng):
    records=[("E",rng.randint(2,7)),("A",5),("C",5),("B",rng.randint(2,7))]
    expected=sorted(records,key=lambda x:(-x[1],x[0]))
    return dict(title="דירוג בשני מפתחות",
        context=f"נתונה records={records!r}. כל tuple מכיל שם וניקוד. בנו ranked חדשה באמצעות sorted ומפתח lambda: ניקוד יורד, ובשוויון שם עולה. המקור אינו משתנה. הדפיסו ranked.",
        code=f"records = {records!r}\nranked = sorted(records, key=lambda item: (-item[1], item[0]))\nprint(ranked)",answer=f"{expected!r}\n",
        explanation="מפתח tuple משווה תחילה את הניקוד השלילי ואחר כך את השם. היפוך הסימן משפיע רק על רכיב הניקוד.",
        hints=["מפתח מיון יכול לכלול שני רכיבים.", "איך מייצגים סדר יורד במספרים בתוך מיון עולה?", "reverse=True היה הופך גם את סדר השמות."],
        mistakes=["reverse=True עם tuple הופך גם את שובר השוויון.", "sort משנה את רשימת המקור ואינו מחזיר רשימה חדשה."],
        tests=[("ranking",f"assert ranked == {expected!r}\nassert records == {records!r}\nassert ranked is not records")])


@family("scope_closure_counter", "scope", ["functions", "arithmetic", "output"], 4, 18, ("trace", "debug"))
def scope_closure_counter(rng):
    start,delta=rng.randint(3,9),rng.randint(2,5)
    code=f"def make_counter(start):\n    value = start\n    def advance(step):\n        nonlocal value\n        value = value + step\n        return value\n    return advance\n\ncounter = make_counter({start})\nfirst = counter({delta})\nsecond = counter(1)\nprint(first, second)"
    return dict(title="מצב שנשמר בסגירה",
        context=f"make_counter מחזירה פונקציה פנימית ששומרת value בין קריאות. הקריאה הראשונה משתמשת בצעד {delta}, והשנייה בצעד 1. השמירה צריכה להיות נפרדת לכל מונה שנוצר.",
        code=code,buggy=code.replace("        nonlocal value\n",""), answer=f"{start+delta} {start+delta+1}\n",
        explanation="nonlocal מפנה למשתנה מההיקף של make_counter. הפונקציה המוחזרת שומרת את אותו תא מצב בין קריאות, בלי משתנה גלובלי.",
        bug_explanation="ללא nonlocal, ההשמה הופכת את value למקומי ל־advance; הקריאה המוקדמת בו מעלה UnboundLocalError.",
        hints=["באיזה היקף value הוגדר?", "האם כל קריאה ל־advance יוצרת מונה חדש?", "nonlocal ו־global פונות להיקפים שונים."],
        mistakes=["הנחה שהמצב מתאפס לאחר return.", "שימוש ב־global משתף מצב שאמור להיות נפרד לכל מונה."],
        tests=[("state",f"assert first == {start+delta}\nassert second == {start+delta+1}"),
               ("independent_instances","another = make_counter(100)\nassert another(2) == 102\nassert another(-2) == 100\nassert counter(0) == second")])


@family("advanced_arguments_score", "advanced_arguments", ["functions", "tuples", "dicts", "for", "arithmetic", "output"], 3, 17)
def advanced_arguments_score(rng):
    a,b,bonus=rng.randint(2,9),rng.randint(2,9),rng.randint(1,5)
    result=a+b+bonus
    return dict(title="פרמטרים מיקומיים ותוספות בשם",
        context=f"כתבו total_score(*parts, **adjustments) המחזירה סכום כל הפרמטרים המיקומיים וכל ערכי התוספות בשם. ללא sum. כל הערכים מספריים, ומספרם יכול להיות אפס. שמרו result עבור total_score({a}, {b}, bonus={bonus}) והדפיסו אותו.",
        code=f"def total_score(*parts, **adjustments):\n    total = 0\n    for value in parts:\n        total = total + value\n    for name in adjustments:\n        total = total + adjustments[name]\n    return total\n\nresult = total_score({a}, {b}, bonus={bonus})\nprint(result)",answer=f"{result}\n",
        explanation="parts הוא tuple של הערכים המיקומיים, ו־adjustments הוא dict. איטרציה ישירה על המילון עוברת על המפתחות, ולכן ניגשים לערך באמצעות המפתח.",
        hints=["בדקו איזה סוג אוסף נוצר מכל צורת פרמטרים.", "סכמו את שני המקורות בנפרד.", "אתחול ל־0 מטפל בקריאה ללא ערכים."],
        mistakes=["חיבור מפתח המילון לסכום במקום ערכו.", "הנחה ש־**kwargs הוא רשימה של ערכים."],
        tests=[("example",f"assert result == {result}"),("empty_and_negative","assert total_score() == 0\nassert total_score(2, -3, adjustment=4) == 3\nassert total_score(a=1, b=2) == 3")])


@family("mutability_nested_alias", "mutability", ["lists", "matrices", "output"], 4, 17, ("trace",))
def mutability_nested_alias(rng):
    initial=rng.randint(2,8); appended=rng.randint(10,18)
    code=f"original = [[{initial}], [0]]\nshallow = original.copy()\nshallow[0].append({appended})\nshallow[1] = [9]\nprint(original)\nprint(shallow)"
    first=[[initial,appended],[0]]; second=[[initial,appended],[9]]
    return dict(title="העתקה רדודה ושינוי פנימי",
        context="השוו בין שינוי של רשימה פנימית לבין החלפת הפניה ברשימה החיצונית. אין צורך ליצור טבלת מעקב נתונה מראש.",
        code=code,answer=f"{first!r}\n{second!r}\n",explanation="copy יוצרת רשימה חיצונית חדשה, אך האיברים הפנימיים עדיין משותפים. append משנה אובייקט פנימי משותף; ההשמה shallow[1] מחליפה רק הפניה במעטפת החדשה.",
        hints=["ציירו שתי רשימות חיצוניות ושתי רשימות פנימיות.", "append משנה את האובייקט שעליו היא מופעלת.", "השמה לאינדקס מחליפה הפניה באוסף שמכיל אותו."],
        mistakes=["הנחה ש־copy מעתיקה את כל הרמות.", "הנחה שכל פעולה על shallow חייבת להשפיע על original."],
        tests=[("aliases",f"assert original == {first!r}\nassert shallow == {second!r}\nassert original is not shallow\nassert original[0] is shallow[0]\nassert original[1] is not shallow[1]")])


@family("matrices_prefix_columns", "matrices", ["functions", "lists", "nested_loops", "for", "conditions", "arithmetic", "output"], 4, 22)
def matrices_prefix_columns(rng):
    matrix=[[rng.randint(0,6) for _ in range(3)] for _ in range(3)]
    expected=[[sum(matrix[k][j] for k in range(i+1)) for j in range(3)] for i in range(3)]
    return dict(title="סכומים מצטברים לאורך עמודות",
        context=f"כתבו column_prefix(matrix) המחזירה מטריצה חדשה שבה תא [r][c] הוא סכום התאים בעמודה c משורה 0 ועד r. הקלט מלבני; [] ו־[[],[]] מותרים. אין לשנות או לשתף שורות עם הקלט. השתמשו בלולאות וללא sum. חשבו result עבור {matrix!r} והדפיסו אותו.",
        code=f"def column_prefix(matrix):\n    result = []\n    for row_index in range(len(matrix)):\n        new_row = []\n        for column in range(len(matrix[row_index])):\n            value = matrix[row_index][column]\n            if row_index > 0:\n                value = value + result[row_index - 1][column]\n            new_row.append(value)\n        result.append(new_row)\n    return result\n\nmatrix = {matrix!r}\nresult = column_prefix(matrix)\nprint(result)",answer=f"{expected!r}\n",
        explanation="כל תא משתמש בתוצאת העמודה מהשורה הקודמת. נבנית שורה חדשה בכל סיבוב, ולכן אין שיתוף שורות. הזמן O(rows+rows*columns), כולל מעבר על שורות גם אם הן ריקות.",
        hints=["אין צורך לסכם מחדש מהשורה הראשונה בכל תא.", "השורה הקודמת בתוצאה כבר מכילה סכום מצטבר.", "אתחלו new_row בתוך הלולאה החיצונית."],
        mistakes=["שימוש באותה רשימת new_row לכל השורות.", "הוספת התא משמאל במקום התא שמעל."],
        tests=[("example",f"assert result == {expected!r}\nassert matrix == {matrix!r}\nassert result[0] is not matrix[0]"),
               ("empty_and_single","assert column_prefix([]) == []\nassert column_prefix([[], []]) == [[], []]\nassert column_prefix([[2], [-2], [3]]) == [[2], [0], [3]]")])


@family("modules_common_cycle", "modules", ["arithmetic", "variables", "output"], 2, 13)
def modules_common_cycle(rng):
    from math import gcd
    first,second=rng.randint(4,12),rng.randint(5,15); result=first*second//gcd(first,second)
    return dict(title="מפגש מחזורי הפעלה",
        context=f"שני חיישנים מופעלים יחד בזמן 0. הראשון חוזר כל {first} דקות והשני כל {second}. בעזרת math.gcd חשבו ב־next_meeting את הזמן החיובי הראשון שבו יפעלו שוב יחד. אין להשתמש בלולאה. הדפיסו next_meeting.",
        code=f"import math\n\nfirst_period = {first}\nsecond_period = {second}\nnext_meeting = first_period * second_period // math.gcd(first_period, second_period)\nprint(next_meeting)",answer=f"{result}\n",
        explanation="הזמן המבוקש הוא הכפולה המשותפת המזערית. למספרים חיוביים היא מכפלת המספרים חלקי המחלק המשותף המרבי.",
        hints=["המפגש חייב להתחלק בשני המחזורים.", "מכפלה משותפת אינה תמיד המזערית.", "הייבוא מאפשר לפנות ל־math.gcd."],
        mistakes=["החזרת gcd עצמו במקום lcm.", "שימוש ב־/ כאשר נדרש זמן שלם מדויק."],
        tests=[("cycle",f"assert next_meeting == {result}\nassert next_meeting % first_period == 0\nassert next_meeting % second_period == 0")])


@family("files_numeric_stream", "files", ["modules", "functions", "strings", "for", "conditions", "arithmetic", "output"], 3, 18)
def files_numeric_stream(rng):
    numbers=[rng.randint(1,20) for _ in range(3)]; contents=f"{numbers[0]}\n\n {numbers[1]} \n{numbers[2]}\n"; result=sum(numbers)
    return dict(title="סכימת קובץ טקסט בזיכרון",
        context=f"כתבו sum_stream(stream) שקוראת שורות מממשק קובץ, מתעלמת משורות ריקות או מרווחים בלבד ומחזירה סכום מספרים שלמים. כל שורה שאינה ריקה היא מספר תקין. אין לסגור stream שקיבלתם מהקורא. הדוגמה משתמשת ב־io.StringIO במקום קובץ בדיסק ותוכנה {contents!r}. צרו stream, חשבו result והדפיסו אותו.",
        code=f"import io\n\ndef sum_stream(stream):\n    total = 0\n    for line in stream:\n        cleaned = line.strip()\n        if cleaned != \"\":\n            total = total + int(cleaned)\n    return total\n\nstream = io.StringIO({contents!r})\nresult = sum_stream(stream)\nprint(result)",answer=f"{result}\n",
        explanation="StringIO מממש ממשק קריאה דומה לקובץ בלי תלות בדיסק. strip מסירה רווחים וירידת שורה לפני בדיקת הריק וההמרה.",
        hints=["כל איטרציה מחזירה שורה כולל אפשרות לירידת שורה.", "בדקו ריק לפני int.", "מי שיצר את המשאב אחראי על מחזור חייו."],
        mistakes=["int על שורה ריקה מעלה ValueError.", "סגירת משאב של הקורא בלי שהחוזה מתיר זאת."],
        tests=[("example",f"assert result == {result}\nassert stream.closed is False"),
               ("empty_and_negative","assert sum_stream(io.StringIO('')) == 0\nassert sum_stream(io.StringIO(' ' + chr(10) + chr(9))) == 0\nassert sum_stream(io.StringIO('-2' + chr(10) + '3')) == 1")])


@family("exceptions_nonnegative_parse", "exceptions", ["functions", "strings", "conditions", "output"], 3, 18, ("write", "trace", "debug"))
def exceptions_nonnegative_parse(rng):
    text=rng.choice([" 12 ","-7","3.5","ready","0"]); fallback=rng.randint(20,40)
    try: number=int(text); result=number if number>=0 else fallback
    except ValueError: result=fallback
    code=f"def read_nonnegative(text, fallback):\n    try:\n        value = int(text)\n    except ValueError:\n        return fallback\n    if value < 0:\n        return fallback\n    return value\n\nresult = read_nonnegative({text!r}, {fallback})\nprint(result)"
    return dict(title="המרה עם ברירת מחדל",
        context=f"כתבו read_nonnegative(text, fallback). text היא מחרוזת. אם int(text) מצליחה והתוצאה אינה שלילית, החזירו אותה; אחרת החזירו fallback, מספר שלם לא שלילי. טפלו ב־ValueError במפורש. הדפיסו result עבור text={text!r}, fallback={fallback}.",
        code=code,buggy=code.replace("if value < 0:","if value <= 0:"),answer=f"{result}\n",
        explanation="ההמרה והבדיקה העסקית נפרדות: חריגה מתארת טקסט שאינו מספר שלם, ושליליות היא ערך תקין תחבירית שאינו מותר בחוזה.",
        bug_explanation="התנאי <=0 דוחה גם אפס, אף שהחוזה מתיר אותו.",
        hints=["שימו בתוך try רק את ההמרה שעלולה להיכשל.", "האם מספר שלילי יוצר חריגה ב־int?", "אפס אינו שלילי."],
        mistakes=["except ללא סוג חריגה מסתיר תקלות אחרות.", "המרת 3.5 דרך float משנה את החוזה שדורש int(text)."],
        tests=[("example",f"assert result == {result}"),("edges","assert read_nonnegative('0', 9) == 0\nassert read_nonnegative('-1', 9) == 9\nassert read_nonnegative('4.5', 9) == 9\nassert read_nonnegative(' 7 ', 9) == 7\nassert read_nonnegative('', 9) == 9")])


@family("oop_capacity_meter", "oop", ["functions", "conditions", "arithmetic", "variables", "output"], 3, 20)
def oop_capacity_meter(rng):
    cap=rng.randint(8,15); first=rng.randint(2,5); second=cap+1
    return dict(title="מונה קיבולת עם פעולה אטומית",
        context=f"ממשו CapacityMeter(capacity), כאשר capacity שלם לא שלילי. בתחילה used=0. המתודה reserve(amount) מחזירה False אם amount אינו חיובי או אם חורגים מהקיבולת, ובמקרים אלה אינה משנה used. אחרת היא מעדכנת used ומחזירה True. בדוגמה capacity={cap}; בצעו reserve({first}), ואז reserve({second}), והדפיסו את שתי התשובות ואת used.",
        code=f"class CapacityMeter:\n    def __init__(self, capacity):\n        self.capacity = capacity\n        self.used = 0\n\n    def reserve(self, amount):\n        if amount <= 0 or self.used + amount > self.capacity:\n            return False\n        self.used = self.used + amount\n        return True\n\nmeter = CapacityMeter({cap})\nfirst = meter.reserve({first})\nsecond = meter.reserve({second})\nprint(first, second, meter.used)",answer=f"True False {first}\n",
        explanation="בודקים את כל תנאי הכישלון לפני עדכון המצב. לכן פעולה שנדחית משאירה את העצם ללא שינוי.",
        hints=["הבדילו בין בדיקת תנאים לבין שינוי תכונות.", "self.used הוא מצב של העצם המסוים.", "ניצול הקיבולת בדיוק מותר."],
        mistakes=["עדכון used לפני בדיקת הקיבולת.", "משתנה מחלקה used היה עלול לשתף מצב בין עצמים."],
        tests=[("example",f"assert first is True\nassert second is False\nassert meter.used == {first}"),
               ("atomic_and_boundary","test_meter = CapacityMeter(4)\nassert test_meter.reserve(0) is False\nassert test_meter.reserve(-2) is False\nassert test_meter.used == 0\nassert test_meter.reserve(4) is True\nassert test_meter.reserve(1) is False\nassert test_meter.used == 4\nassert CapacityMeter(4).used == 0")])


@family("oop_temperature_range", "oop", ["functions", "conditions", "arithmetic", "output"], 2, 18)
def oop_temperature_range(rng):
    low=rng.randint(10,20);high=low+rng.randint(5,10); value=low-2
    return dict(title="תחום מותר כעצם",
        context=f"ממשו AllowedRange(low, high), כאשר low<=high. המתודה clamp(value) מחזירה low אם הערך קטן מהתחום, high אם הוא גדול ממנו, ואת הערך עצמו אחרת. המתודה אינה משנה את הגבולות. צרו תחום [{low},{high}], חשבו result עבור {value} והדפיסו אותו.",
        code=f"class AllowedRange:\n    def __init__(self, low, high):\n        self.low = low\n        self.high = high\n\n    def clamp(self, value):\n        if value < self.low:\n            return self.low\n        if value > self.high:\n            return self.high\n        return value\n\nallowed = AllowedRange({low}, {high})\nresult = allowed.clamp({value})\nprint(result)",answer=f"{low}\n",
        explanation="העצם מחזיק את הגבולות, והמתודה מחשבת תוצאה בהתאם להם. אין צורך לעדכן שום תכונה בעת הבדיקה.",
        hints=["שמרו את הגבולות בבנאי.", "טפלו בשני צדי התחום בנפרד.", "שוויון לגבול הוא ערך תקף בתוך התחום."],
        mistakes=["שינוי low או high כדי להתאים לערך.", "שימוש בשם low בלי self בתוך מתודה."],
        tests=[("example",f"assert result == {low}\nassert allowed.low == {low}\nassert allowed.high == {high}"),
               ("boundaries","r = AllowedRange(2, 5)\nassert r.clamp(2) == 2\nassert r.clamp(5) == 5\nassert r.clamp(3) == 3\nassert r.clamp(9) == 5\nassert AllowedRange(4, 4).clamp(0) == 4")])


@family("inheritance_processing_fee", "inheritance", ["oop", "functions", "arithmetic", "output"], 3, 20)
def inheritance_processing_fee(rng):
    base,units,discount=rng.randint(12,20),rng.randint(2,6),rng.randint(2,5)
    result=base*units-discount
    return dict(title="הרחבת מחיר באמצעות ירושה",
        context=f"ממשו ProcessingPlan(unit_price) עם price(units) המחזירה unit_price*units. מחלקה נגזרת DiscountPlan מוסיפה discount קבוע להזמנה, ו־price מפחיתה אותו מהתוצאה של super().price. הבטיחו בחוזה הקלט שעלות הבסיס לפחות ההנחה. צרו DiscountPlan({base},{discount}), חשבו result עבור {units} יחידות והדפיסו.",
        code=f"class ProcessingPlan:\n    def __init__(self, unit_price):\n        self.unit_price = unit_price\n\n    def price(self, units):\n        return self.unit_price * units\n\nclass DiscountPlan(ProcessingPlan):\n    def __init__(self, unit_price, discount):\n        super().__init__(unit_price)\n        self.discount = discount\n\n    def price(self, units):\n        return super().price(units) - self.discount\n\nplan = DiscountPlan({base}, {discount})\nresult = plan.price({units})\nprint(result)",answer=f"{result}\n",
        explanation="המחלקה הנגזרת משתמשת בחישוב המחיר של האב ומוסיפה שינוי מוגדר. super מפנה למימוש הבא בשרשרת הירושה בלי לשכפל את הנוסחה.",
        hints=["אתחלו את חלק האב בעזרת super.", "שמרו רק את ההנחה בחלק הנגזר.", "ההנחה קבועה להזמנה, לא לכל יחידה."],
        mistakes=["קריאה ל־self.price מתוך price יוצרת רקורסיה.", "הפחתת ההנחה לפני הכפלה הופכת אותה להנחה לכל יחידה."],
        tests=[("example",f"assert result == {result}"),("polymorphism","assert ProcessingPlan(10).price(3) == 30\nassert DiscountPlan(10, 4).price(3) == 26\nassert DiscountPlan(10, 0).price(2) == 20")])


@family("advanced_oop_nonnegative_descriptor", "advanced_oop", ["oop", "exceptions", "functions", "conditions", "output"], 4, 25)
def advanced_oop_nonnegative_descriptor(rng):
    initial=rng.randint(2,8);updated=rng.randint(9,15)
    return dict(title="תכונה מנוהלת עם אימות",
        context=f"ממשו Stock עם property בשם quantity. הבנאי וההשמה לתכונה יקבלו מספר שלם לא שלילי; ערך שלילי יעלה ValueError לפני שינוי המצב. אין צורך לטפל בסוגים שאינם int. אחסנו בתכונה הפנימית _quantity. צרו Stock({initial}), עדכנו ל־{updated}, והדפיסו quantity.",
        code=f"class Stock:\n    def __init__(self, quantity):\n        self.quantity = quantity\n\n    @property\n    def quantity(self):\n        return self._quantity\n\n    @quantity.setter\n    def quantity(self, value):\n        if value < 0:\n            raise ValueError(\"quantity must be nonnegative\")\n        self._quantity = value\n\nstock = Stock({initial})\nstock.quantity = {updated}\nprint(stock.quantity)",answer=f"{updated}\n",
        explanation="הבנאי משתמש באותה property ולכן האימות אינו משוכפל. הערך נכתב ל־_quantity כדי לא להפעיל שוב את ה־setter של quantity.",
        hints=["property מאפשרת גישה כמו תכונה עם לוגיקה של מתודה.", "שם האחסון הפנימי חייב להיות שונה.", "בדקו תקינות לפני שינוי המצב."],
        mistakes=["self.quantity = value בתוך ה־setter גורם לרקורסיה.", "כתיבה לפני raise משאירה מצב לא תקין לאחר החריגה."],
        tests=[("example",f"assert stock.quantity == {updated}"),("rejected_update","edge = Stock(0)\nassert edge.quantity == 0\nrejected = False\ntry:\n    edge.quantity = -1\nexcept ValueError:\n    rejected = True\nassert rejected is True\nassert edge.quantity == 0")])


@family("iterators_bounded_steps", "iterators", ["oop", "exceptions", "functions", "conditions", "arithmetic", "lists", "output"], 4, 24)
def iterators_bounded_steps(rng):
    start,stop,step=rng.randint(1,4),rng.randint(13,20),rng.randint(2,4)
    expected=list(range(start,stop,step))
    return dict(title="איטרטור של דגימות חסומות",
        context=f"ממשו StepIterator(start, stop, step), עם step חיובי. __iter__ מחזירה self. __next__ מחזירה את הערך הנוכחי ומקדמת ב־step, ועוצרת ב־StopIteration כאשר current>=stop. האיטרטור חד־פעמי; אין לאפסו ב־__iter__. צרו אותו עבור {start},{stop},{step}, המירו לרשימה בשם result והדפיסו.",
        code=f"class StepIterator:\n    def __init__(self, start, stop, step):\n        self.current = start\n        self.stop = stop\n        self.step = step\n\n    def __iter__(self):\n        return self\n\n    def __next__(self):\n        if self.current >= self.stop:\n            raise StopIteration\n        value = self.current\n        self.current = self.current + self.step\n        return value\n\niterator = StepIterator({start}, {stop}, {step})\nresult = list(iterator)\nprint(result)",answer=f"{expected!r}\n",
        explanation="__next__ שומרת את הערך להחזרה לפני ההתקדמות. לאחר מיצוי, כל קריאה נוספת ממשיכה להעלות StopIteration.",
        hints=["חוזה האיטרטור מחייב להחזיר ערך אחד בכל next.", "הבדיקה מתבצעת לפני ההחזרה.", "איטרטור ואוסף שניתן לאיטרציה מחדש אינם אותו חוזה."],
        mistakes=["איפוס current בכל __iter__ משבש חד־פעמיות.", "החזרת None במקום העלאת StopIteration."],
        tests=[("example",f"assert result == {expected!r}\nassert list(iterator) == []"),("empty_and_boundary","assert list(StepIterator(4, 4, 2)) == []\nassert list(StepIterator(1, 2, 3)) == [1]\nassert list(StepIterator(0, 5, 2)) == [0, 2, 4]")])


@family("builtins_parallel_quality", "builtins", ["lists", "tuples", "comprehensions", "conditions", "output"], 3, 14)
def builtins_parallel_quality(rng):
    observed=[rng.randint(3,15) for _ in range(5)]; targets=[rng.randint(6,12) for _ in range(5)]
    flags=[a>=b for a,b in zip(observed,targets)]; result=all(flags)
    return dict(title="בדיקות זוגיות על שתי רשימות",
        context=f"נתונות observed={observed} ו־targets={targets}, באותו אורך. בנו flags באמצעות zip ו־list comprehension, כך שכל איבר מציין אם המדידה לפחות היעד שלה. חשבו passed באמצעות all והדפיסו flags ואז passed. כאשר שתי הרשימות ריקות, כל הדרישות מתקיימות ולכן passed=True.",
        code=f"observed = {observed!r}\ntargets = {targets!r}\nflags = [actual >= target for actual, target in zip(observed, targets)]\npassed = all(flags)\nprint(flags)\nprint(passed)",answer=f"{flags!r}\n{result}\n",
        explanation="zip מזווג מיקומים. all בודקת שכל דגל True; באוסף ריק היא מחזירה True. החוזה קובע אורכים שווים, ולכן אין כאן קיצור שקט של זוגות.",
        hints=["יש להתאים מדידה ויעד לפי מיקום.", "הפרידו בין רשימת התוצאות לבין ההחלטה הכוללת.", "all ו־any עונות לשאלות שונות."],
        mistakes=["any מאשרת גם כאשר רק מדידה אחת עוברת.", "שימוש ב־zip ללא חוזה אורכים עלול להשמיט זנב."],
        tests=[("flags",f"assert flags == {flags!r}\nassert passed is {result}\nassert all([]) is True")])


@family("numpy_masked_columns", "numpy", ["modules", "lists", "matrices", "tuples", "variables", "output"], 3, 18)
def numpy_masked_columns(rng):
    data=[[rng.randint(1,9) for _ in range(3)] for _ in range(4)]; threshold=rng.randint(4,6)
    expected=[sum(row[j] for row in data if row[0]>=threshold) for j in range(3)]
    return dict(title="סינון שורות וסכומי עמודות",
        context=f"צרו מערך NumPy בשם data מהנתונים {data!r}. בחרו את השורות שבהן העמודה הראשונה לפחות {threshold}, וחשבו sums של כל עמודה רק בשורות שנבחרו. ללא לולאות Python. הדפיסו sums.tolist(). גם אם אף שורה לא נבחרת, צריכה להתקבל תוצאה באורך 3 של אפסים.",
        code=f"import numpy as np\n\ndata = np.array({data!r})\nselected = data[data[:, 0] >= {threshold}]\nsums = selected.sum(axis=0)\nprint(sums.tolist())",answer=f"{expected!r}\n",
        explanation="מסכה חד־ממדית בוחרת שורות. axis=0 מסכם לאורך ממד השורות ומשאיר תוצאה אחת לכל עמודה.",
        hints=["בחרו קודם את העמודה שעל פיה מסננים.", "המסכה צריכה להיות באורך מספר השורות.", "שאלו איזה ממד צריך להצטמצם בסכימה."],
        mistakes=["axis=1 מסכם כל שורה במקום כל עמודה.", "מסכה לכל תאי המערך משטיחה את הבחירה."],
        tests=[("sums",f"assert sums.tolist() == {expected!r}\nassert sums.shape == (3,)"),("empty_selection","empty = data[data[:, 0] > 100]\nassert empty.sum(axis=0).tolist() == [0, 0, 0]")])


@family("numpy_broadcast_center", "numpy", ["modules", "lists", "matrices", "arithmetic", "output"], 4, 20)
def numpy_broadcast_center(rng):
    base=rng.randint(2,8); data=[[base,base+2],[base+4,base+6],[base+8,base+10]]
    expected=[[-4.0,-4.0],[0.0,0.0],[4.0,4.0]]
    return dict(title="מרכוז לפי עמודה עם שידור",
        context=f"צרו data כמערך float מהנתונים {data!r}. חשבו means עבור כל עמודה, ובנו centered = data - means ללא לולאות. אין לשנות data. הדפיסו centered.tolist(). הסבירו מדוע הצורות מתאימות ל־broadcasting.",
        code=f"import numpy as np\n\ndata = np.array({data!r}, dtype=float)\nmeans = data.mean(axis=0)\ncentered = data - means\nprint(centered.tolist())",answer=f"{expected!r}\n",
        explanation="data בצורה (3,2), ו־means בצורה (2,). NumPy מתאים את הממד האחרון ומשדר את שני הממוצעים לכל שורה.",
        hints=["ממוצע נדרש לכל עמודה ולא לכל המערך.", "רשמו את shape של כל צד.", "חיסור רגיל יוצר תוצאה חדשה; -= היה משנה את המקור."],
        mistakes=["mean ללא axis יוצר ממוצע כולל.", "הנחה ש־broadcasting מחייב להעתיק ידנית את שורת הממוצעים."],
        tests=[("centered",f"assert centered.tolist() == {expected!r}\nassert data.tolist() == {[[float(x) for x in row] for row in data]!r}\nassert np.allclose(centered.mean(axis=0), [0, 0])")])


@family("numpy_random_repeatable_trials", "numpy_random", ["numpy", "modules", "output"], 3, 20)
def numpy_random_repeatable_trials(rng):
    seed=rng.randint(100,999); count=rng.choice([120,240,360,480]); probability=rng.choice([0.2,0.35,0.6,0.8])
    return dict(title="ניסוי בינומי שניתן לשחזר",
        context=f"צרו np.random.default_rng עם seed={seed}, והגרילו samples של {count} ניסויי ברנולי, כלומר binomial עם n=1 ו־p={probability}. צרו מחולל חדש עם אותו seed וקבלו repeated עם אותם פרמטרים. הדפיסו מספר דגימות, ואחריו bool של שוויון המערכים. אין להשתמש במצב אקראי גלובלי. אין לדרוש שממוצע המדגם יהיה בדיוק p.",
        code=f"import numpy as np\n\ngenerator = np.random.default_rng({seed})\nsamples = generator.binomial(1, {probability}, size={count})\nrepeated = np.random.default_rng({seed}).binomial(1, {probability}, size={count})\nprint(samples.size)\nprint(bool(np.array_equal(samples, repeated)))",answer=f"{count}\nTrue\n",
        explanation="שני מחוללים נפרדים עם אותו seed ואותה סדרת קריאות מאפשרים שחזור בסביבה ובגרסת ספרייה קבועות. זה אינו מבטיח התפלגות מדגמית מדויקת או זהות בין כל גרסאות הספרייה.",
        hints=["השתמשו במופע Generator ולא בפונקציות גלובליות.", "המחולל השני צריך להתחיל מחדש מאותו seed.", "בדקו תכונות דטרמיניסטיות בלי לדרוש תוצאה סטטיסטית מדויקת."],
        mistakes=["שתי קריאות עוקבות לאותו מחולל אינן מתחילות מאותו מצב.", "מבחן שדורש mean()==p עלול להיכשל באופן טבעי."],
        tests=[("reproducibility",f"assert samples.shape == ({count},)\nassert bool(np.array_equal(samples, repeated))\nassert bool(np.all((samples == 0) | (samples == 1)))")])


@family("numpy_ufunc_guarded_divide", "numpy_ufunc", ["numpy", "modules", "lists", "output"], 4, 21)
def numpy_ufunc_guarded_divide(rng):
    base=rng.randint(2,6); counts=[base*2,9,base*4,0]; seconds=[2,0,4,0];expected=[float(base),0.0,float(base),0.0]
    return dict(title="חלוקה עם מסכה וללא ערכים לא מוגדרים",
        context=f"נתונים counts={counts} ו־seconds={seconds}. צרו מערכי float וחשבו rates=counts/seconds רק כאשר seconds!=0. במקומות האחרים התוצאה חייבת להיות 0. השתמשו ב־np.divide עם out מאותחל ו־where, ללא לולאה. הדפיסו rates.tolist().",
        code=f"import numpy as np\n\ncounts = np.array({counts!r}, dtype=float)\nseconds = np.array({seconds!r}, dtype=float)\nrates = np.zeros_like(counts)\nnp.divide(counts, seconds, out=rates, where=seconds != 0)\nprint(rates.tolist())",answer=f"{expected!r}\n",
        explanation="where מונעת ביצוע חלוקה במיקומים המסומנים False. out מאותחל לאפס מבטיח שערכים שנדילגו יהיו מוגדרים.",
        hints=["מסכת ההיתר תלויה במכנה.", "where אינה קובעת לבדה את ערכי המיקומים שנדילגו.", "הכינו מראש מערך out מלא באפסים."],
        mistakes=["out לא מאותחל עלול להשאיר זיכרון לא מוגדר במיקומים שנדילגו.", "חלוקה לפני המסכה עדיין מחלקת באפס."],
        tests=[("safe_rates",f"assert rates.tolist() == {expected!r}\nassert bool(np.all(np.isfinite(rates)))\nassert rates[1] == 0\nassert rates[3] == 0")])


@family("pandas_group_approved", "pandas", ["modules", "dicts", "lists", "output"], 3, 20)
def pandas_group_approved(rng):
    a,b,c,d=[rng.randint(3,15) for _ in range(4)]
    data={"team":["A","B","A","B"],"hours":[a,b,c,d],"approved":[True,False,True,True]}; expected={"A":a+c,"B":d}
    return dict(title="סיכום שעות שאושרו לפי צוות",
        context=f"צרו DataFrame בשם frame מהנתונים {data!r}. סננו approved=True, סכמו hours לפי team בסדר שמות עולה, ושמרו Series בשם totals. הדפיסו totals.to_dict(). אין לשנות frame, ואין לכלול שורות שלא אושרו.",
        code=f"import pandas as pd\n\nframe = pd.DataFrame({data!r})\napproved = frame.loc[frame[\"approved\"]]\ntotals = approved.groupby(\"team\", sort=True)[\"hours\"].sum()\nprint(totals.to_dict())",answer=f"{expected!r}\n",
        explanation="הסינון מתבצע לפני groupby, ולכן שעות שלא אושרו אינן משתתפות בסכום. בחירה מפורשת של hours מונעת אגרגציה של עמודות אחרות.",
        hints=["השתמשו במסכה הבוליאנית של approved.", "בחרו עמודה מספרית אחת לפני sum.", "sort=True מגדיר סדר צפוי של הקבוצות."],
        mistakes=["סכימה לפני סינון כוללת גם שורות שלא אושרו.", "שימוש ב־count מחשב מספר רשומות במקום שעות."],
        tests=[("totals",f"assert totals.to_dict() == {expected!r}\nassert len(frame) == 4\nassert frame['hours'].tolist() == {[a,b,c,d]!r}")])


@family("pandas_merge_missing_category", "pandas", ["modules", "dicts", "lists", "output"], 4, 24)
def pandas_merge_missing_category(rng):
    first,second,third=[rng.randint(1,8) for _ in range(3)]
    orders={"product":["p1","p3","p2"],"units":[first,second,third]};catalog={"product":["p1","p2"],"category":["office","lab"]}
    expected=["office","unknown","lab"]
    return dict(title="צירוף עם מוצר ללא קטגוריה",
        context=f"orders נבנה מהנתונים {orders!r}; catalog נבנה מ־{catalog!r}. צרפו קטגוריה לכל הזמנה ב־left merge על product, עם validate='many_to_one' ו־sort=False. החליפו קטגוריה חסרה ב־unknown, שמרו joined, והדפיסו את רשימת category. כל הזמנה חייבת להישמר ובסדר המקורי.",
        code=f"import pandas as pd\n\norders = pd.DataFrame({orders!r})\ncatalog = pd.DataFrame({catalog!r})\njoined = orders.merge(catalog, on=\"product\", how=\"left\", sort=False, validate=\"many_to_one\")\njoined[\"category\"] = joined[\"category\"].fillna(\"unknown\")\nprint(joined[\"category\"].tolist())",answer=f"{expected!r}\n",
        explanation="left join שומר את רשומות ההזמנות, גם בלי התאמה בקטלוג. validate בודקת שלכל מוצר יש לכל היותר שורת קטלוג אחת, כדי למנוע הכפלת הזמנות.",
        hints=["איזו טבלה מגדירה את הרשומות שאסור לאבד?", "החלפת החסר נעשית אחרי הצירוף.", "יחס many_to_one הוא חלק מחוזה הנתונים."],
        mistakes=["inner join משמיט את p3.", "קטלוג עם כפילות מפתח יכול להכפיל שורות ללא validate."],
        tests=[("left_join",f"assert joined['category'].tolist() == {expected!r}\nassert joined['product'].tolist() == ['p1', 'p3', 'p2']\nassert joined['units'].tolist() == {[first,second,third]!r}\nassert len(joined) == len(orders)")])


@family("pandas_missing_fill_column", "pandas", ["modules", "dicts", "lists", "output"], 3, 19)
def pandas_missing_fill_column(rng):
    a=rng.randint(10,20)*2;b=a+rng.randint(2,8)*2;mean=(a+b)/2;expected=[float(a),mean,float(b),mean]
    data={"score":[a,None,b,None],"label":["r1","r2","r3","r4"]}
    return dict(title="השלמת ערכים חסרים בעמודה אחת",
        context=f"צרו original מהנתונים {data!r}. צרו עותק frame, מלאו ערכים חסרים ב־score בממוצע הערכים הקיימים באותה עמודה, והדפיסו score.tolist(). אין לשנות original ואין לגעת ב־label. מובטח שלפחות ציון אחד קיים.",
        code=f"import pandas as pd\n\noriginal = pd.DataFrame({data!r})\nframe = original.copy()\nmean_score = frame[\"score\"].mean()\nframe[\"score\"] = frame[\"score\"].fillna(mean_score)\nprint(frame[\"score\"].tolist())",answer=f"{expected!r}\n",
        explanation="mean מתעלמת מערכים חסרים כברירת מחדל. ההשמה לעמודה בעותק שומרת על original, ומטפלת רק ב־score.",
        hints=["צרו עותק לפני העדכון.", "חשבו ממוצע לפני מילוי החסרים.", "בחרו רק את העמודה הרלוונטית."],
        mistakes=["מילוי אפסים לפני חישוב הממוצע מטה את הערך.", "הנחה שאפשר להסיק ממוצע כאשר כל העמודה חסרה; החוזה כאן מונע זאת."],
        tests=[("imputation",f"assert frame['score'].tolist() == {expected!r}\nassert int(original['score'].isna().sum()) == 2\nassert frame['label'].tolist() == ['r1', 'r2', 'r3', 'r4']")])


@family("matplotlib_line_labels", "matplotlib", ["modules", "lists", "tuples", "output"], 2, 18)
def matplotlib_line_labels(rng):
    points=[rng.randint(2,8) for _ in range(4)]
    return dict(title="גרף עם צירים ונתונים נבדקים",
        context=f"בנו באמצעות plt.subplots תרשים קו לימים [1,2,3,4] ולמדידות {points}. שמרו fig ו־ax. הגדירו xlabel='Day', ylabel='Count', title='Daily observations'. אין לפתוח חלון או לשמור קובץ. הדפיסו מספר קווים ו־xlabel. את הנתונים יש לבדוק גם דרך אובייקט הקו, ולא רק במבט על הגרף.",
        code=f"import matplotlib.pyplot as plt\n\ndays = [1, 2, 3, 4]\ncounts = {points!r}\nfig, ax = plt.subplots()\nax.plot(days, counts, marker=\"o\")\nax.set_xlabel(\"Day\")\nax.set_ylabel(\"Count\")\nax.set_title(\"Daily observations\")\nprint(len(ax.lines), ax.get_xlabel())",answer="1 Day\n",
        explanation="ממשק העצמים של Matplotlib קושר את כל השינויים ל־ax מוגדר. התוויות הן חלק מקריאות הגרף, ובדיקת נתוני Line2D משלימה בדיקה חזותית.",
        hints=["plt.subplots מחזירה Figure ו־Axes.", "הפעילו את פעולות הגרף על ax.", "אובייקט הקו שומר את נתוני x ו־y."],
        mistakes=["היפוך x ו־y משנה את משמעות הגרף.", "גרף תקין טכנית עם תוויות חסרות עדיין אינו מסביר את הנתונים."],
        tests=[("plot_contract",f"assert len(ax.lines) == 1\nassert ax.lines[0].get_xdata().tolist() == [1, 2, 3, 4]\nassert ax.lines[0].get_ydata().tolist() == {points!r}\nassert ax.get_ylabel() == 'Count'\nassert ax.get_title() == 'Daily observations'\nplt.close(fig)")])


@family("matplotlib_compare_panels", "matplotlib", ["modules", "lists", "tuples", "output"], 3, 22)
def matplotlib_compare_panels(rng):
    before=[rng.randint(5,15) for _ in range(3)];after=[x-rng.randint(1,4) for x in before]
    return dict(title="שני תרשימים עם סולם משותף",
        context=f"צרו fig, axes באמצעות plt.subplots(1,2,sharey=True). בצד הראשון בנו תרשים עמודות של before={before}, ובשני after={after}, במיקומים [0,1,2]. כותרות: Before ו־After. אין לפתוח חלון או לכתוב קובץ. הדפיסו את מספר העמודות בכל צד. הסבירו מדוע סולם y משותף נחוץ להשוואה חזותית הוגנת.",
        code=f"import matplotlib.pyplot as plt\n\nbefore = {before!r}\nafter = {after!r}\nfig, axes = plt.subplots(1, 2, sharey=True)\naxes[0].bar([0, 1, 2], before)\naxes[1].bar([0, 1, 2], after)\naxes[0].set_title(\"Before\")\naxes[1].set_title(\"After\")\nprint(len(axes[0].patches), len(axes[1].patches))",answer="3 3\n",
        explanation="sharey=True מקשר את גבולות ציר y. ללא סולם משותף, עמודות בגבהים חזותיים דומים עלולות לייצג כמויות שונות.",
        hints=["כל צד הוא Axes נפרד.", "בחרו שיתוף y בעת יצירת הצירים.", "בדקו גם את גובה כל עמודה באובייקט התרשים."],
        mistakes=["אותו figsize אינו מבטיח סולם ערכים משותף.", "ציור שתי הסדרות באותו ax אינו יוצר שני לוחות."],
        tests=[("panels",f"assert [bar.get_height() for bar in axes[0].patches] == {before!r}\nassert [bar.get_height() for bar in axes[1].patches] == {after!r}\nassert axes[0].get_shared_y_axes().joined(axes[0], axes[1])\nplt.close(fig)")])


@family("seaborn_heatmap_counts", "seaborn", ["matplotlib", "numpy", "modules", "lists", "matrices", "tuples", "output"], 3, 22)
def seaborn_heatmap_counts(rng):
    values=[[rng.randint(0,9) for _ in range(3)] for _ in range(2)]
    return dict(title="מפת חום עם ערכים מפורשים",
        context=f"צרו מטריצת counts מהערכים {values!r}. בנו fig,ax והציגו באמצעות sns.heatmap מפת חום עם annot=True, fmt='d', cbar=False. הגדירו xlabel='Slot', ylabel='Team'. אין לפתוח חלון או לכתוב קובץ. הדפיסו את מספר תוויות הערכים שנוצרו.",
        code=f"import numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\ncounts = np.array({values!r})\nfig, ax = plt.subplots()\nsns.heatmap(counts, annot=True, fmt=\"d\", cbar=False, ax=ax)\nax.set_xlabel(\"Slot\")\nax.set_ylabel(\"Team\")\nprint(len(ax.texts))",answer="6\n",
        explanation="annot מוסיפה את הערך של כל תא, כך שהקורא אינו תלוי רק בצבע. fmt='d' מתאים לנתונים שלמים. בשאלה הוגדר להסיר את סרגל הצבע ולהציג את המספרים במפורש.",
        hints=["העבירו ax כדי לקבוע היכן יופיע הגרף.", "בחרו פורמט שמתאים לסוג הנתונים.", "מספר התוויות צריך להיות מספר התאים."],
        mistakes=["fmt='d' עם נתוני float אינו מתאים ללא המרה.", "אובדן משמעות הצירים כאשר אין תוויות."],
        tests=[("heatmap",f"assert len(ax.texts) == 6\nassert [label.get_text() for label in ax.texts] == {[str(v) for row in values for v in row]!r}\nassert ax.get_xlabel() == 'Slot'\nassert ax.get_ylabel() == 'Team'\nplt.close(fig)")])


@family("algorithms_linear_merge", "algorithms", ["functions", "lists", "while", "conditions", "arithmetic", "output"], 4, 25, ("write", "trace", "improve"))
def algorithms_linear_merge(rng):
    left=sorted(rng.sample(range(1,20),4));right=sorted(rng.sample(range(1,20),3));expected=sorted(left+right)
    core="def merge_sorted(left, right):\n    result = []\n    i = 0\n    j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            result.append(left[i])\n            i = i + 1\n        else:\n            result.append(right[j])\n            j = j + 1\n    while i < len(left):\n        result.append(left[i])\n        i = i + 1\n    while j < len(right):\n        result.append(right[j])\n        j = j + 1\n    return result"
    tail=f"\n\nleft = {left!r}\nright = {right!r}\nresult = merge_sorted(left, right)\nprint(result)"
    slow="def merge_sorted(left, right):\n    pending_left = left.copy()\n    pending_right = right.copy()\n    result = []\n    while len(pending_left) > 0 and len(pending_right) > 0:\n        if pending_left[0] <= pending_right[0]:\n            result.append(pending_left.pop(0))\n        else:\n            result.append(pending_right.pop(0))\n    return result + pending_left + pending_right"
    return dict(title="מיזוג ליניארי בלי הסרה מראש רשימה",
        context=f"ממשו merge_sorted(left,right) לשתי רשימות שלמים ממוינות בסדר עולה. החזירו רשימה חדשה, שמרו כפילויות ואל תשנו קלט. הזמן הנדרש O(n+m), ללא sorted וללא sort. בעת שוויון יש לבחור קודם מהשמאלית. הדוגמה היא left={left}, right={right}; הדפיסו result.",
        code=core+tail,slow_code=slow+tail,
        improvement_task="הקוד הנתון משתמש ב־pop(0), פעולה המזיזה איברים ברשימת Python. הסבירו מדוע הוא עלול להיות ריבועי ושכתבו אותו לסריקה ליניארית באמצעות אינדקסים.",
        answer=f"{expected!r}\n",explanation="בכל איטרציה אחד האינדקסים מתקדם. כל איבר נבחר ומוסף פעם אחת, ולא מוסרים מראש רשימה. הזמן O(n+m), והזיכרון לתוצאה O(n+m).",
        hints=["שמרו את המיקום הבא בכל רשימה במקום לשנות אותה.", "בחרו את הקטן מבין שני האיברים שטרם מוזגו.", "לאחר שרשימה נגמרת, העתיקו את זנב האחרת."],
        mistakes=["pop(0) אינו O(1) ברשימת Python.", "תנאי < במקום <= אינו שומר עדיפות שמאלית בשוויון."],
        tests=[("example",f"assert result == {expected!r}\nassert left == {left!r}\nassert right == {right!r}"),
               ("edge_cases","assert merge_sorted([], []) == []\nassert merge_sorted([], [1, 2]) == [1, 2]\nassert merge_sorted([1, 1], [1]) == [1, 1, 1]\nassert merge_sorted([-3, 0], [-2, 4]) == [-3, -2, 0, 4]")])


@family("algorithms_shortest_route_count", "algorithms", ["functions", "dicts", "lists", "while", "for", "nested_loops", "conditions", "arithmetic", "output"], 5, 35)
def algorithms_shortest_route_count(rng):
    prefix=rng.choice(["v","node","room","hub"]);a,b,c,d,e=[prefix+str(i) for i in range(1,6)];extra=rng.choice([True,False])
    graph={a:[b,c],b:[d],c:[d] + ([e] if extra else []),d:[e],e:[]};expected=1 if extra else 2
    code="def shortest_route_count(graph, start, target):\n    distance = {start: 0}\n    ways = {start: 1}\n    queue = [start]\n    head = 0\n    while head < len(queue):\n        current = queue[head]\n        head = head + 1\n        for neighbor in graph[current]:\n            next_distance = distance[current] + 1\n            if neighbor not in distance:\n                distance[neighbor] = next_distance\n                ways[neighbor] = ways[current]\n                queue.append(neighbor)\n            elif distance[neighbor] == next_distance:\n                ways[neighbor] = ways[neighbor] + ways[current]\n    if target not in ways:\n        return 0\n    return ways[target]"
    return dict(title="ספירת מסלולים קצרים ביותר בגרף",
        context=f"הגרף המכוון הלא־ממושקל מיוצג במילון רשימות שכנות: {graph!r}. כל צומת מופיע כמפתח, וללא קשתות כפולות. start ו־target הם מפתחות קיימים. כתבו shortest_route_count(graph,start,target) המחזירה את מספר המסלולים בעלי מספר הקשתות המזערי. ללא מסלול החזירו 0; אם start==target ספרו מסלול ריק יחיד. השתמשו ב־BFS ותור עם אינדקס ראש, בלי pop(0), בלי לשנות את הקלט. זמן O(V+E), תחת מודל פעולות מילון קבועות וחיבור מספרים בעלות יחידה. הדפיסו result עבור {a!r} אל {e!r}.",
        code=code+f"\n\ngraph = {graph!r}\nresult = shortest_route_count(graph, {a!r}, {e!r})\nprint(result)",answer=f"{expected}\n",
        explanation="BFS מעבד צמתים לפי מרחק עולה. בגילוי ראשון שומרים מרחק ומספר דרכים; כאשר מוצאים דרך נוספת באותו מרחק, מוסיפים את מספר הדרכים של הקודם. דרך ארוכה יותר אינה משפיעה. אינדקס ראש מונע הזזת איברי התור. מספר המסלולים עשוי להיות גדול, ולכן עלות הביטים של חיבורים אינה כלולה בניתוח יחידת־העלות.",
        hints=["מרחק לבדו אינו מספיק; נדרש גם מונה דרכים לכל צומת.", "הבחינו בין גילוי ראשון לבין מסלול נוסף באותו אורך.", "אל תוסיפו שוב לתור צומת שכבר התגלה."],
        mistakes=["ספירת כל מסלול, גם אם הוא ארוך מהמזערי.", "איפוס ways כאשר מתגלה מסלול נוסף קצר באותה מידה.", "שימוש בתור עם pop(0) פוגע בחסם הזמן."],
        tests=[("example",f"assert result == {expected}\nassert graph == {graph!r}"),
               ("graph_boundaries","assert shortest_route_count({'s': []}, 's', 's') == 1\nassert shortest_route_count({'s': [], 't': []}, 's', 't') == 0\nassert shortest_route_count({'s': ['a', 'b'], 'a': ['t'], 'b': ['t'], 't': []}, 's', 't') == 2\nassert shortest_route_count({'s': ['a'], 'a': ['s', 't'], 't': []}, 's', 't') == 1")])


@family("projects_service_queue", "projects", ["lists", "for", "conditions", "arithmetic", "variables", "output"], 4, 30, ("project", "write", "trace"))
def projects_service_queue(rng):
    cap=rng.randint(7,12); arrivals=[rng.randint(2,9) for _ in range(5)];service=[rng.randint(2,6) for _ in range(5)];waiting=0;rejected=0;done=[]
    for new,slots in zip(arrivals,service):
        accepted=min(new,cap-waiting);rejected+=new-accepted;waiting+=accepted;completed=min(slots,waiting);waiting-=completed;done.append(completed)
    return dict(title="מערכת תור יומית בשלבים",
        context=f"בנו סימולציית שירות בת חמישה ימים. capacity={cap} היא הקיבולת המרבית של הממתינים, ובתחילה waiting=0. arrivals={arrivals}, service={service}. בכל יום: (1) קלטו לתור כמה שניתן מההגעות החדשות, ואת היתר הוסיפו ל־rejected; (2) טפלו במספר המרבי המותר לפי service ובפועל לפי הממתינים; (3) הוסיפו מספר מטופלים לרשימה completed. אין להעביר נדחים ליום הבא. ללא פונקציות, מחלקות או min/max. הדפיסו completed, ואז rejected ו־waiting. הסבירו מה נבדק בכל שלב וכיצד תבדקו יום עם 0 הגעות או 0 שירות.",
        code=f"capacity = {cap}\narrivals = {arrivals!r}\nservice = {service!r}\nwaiting = 0\nrejected = 0\ncompleted = []\nfor day in range(len(arrivals)):\n    free = capacity - waiting\n    accepted = arrivals[day]\n    if accepted > free:\n        accepted = free\n    rejected = rejected + arrivals[day] - accepted\n    waiting = waiting + accepted\n    treated = service[day]\n    if treated > waiting:\n        treated = waiting\n    waiting = waiting - treated\n    completed.append(treated)\nprint(completed)\nprint(rejected, waiting)",answer=f"{done!r}\n{rejected} {waiting}\n",
        explanation="סדר האירועים הוא חלק מהמודל: ההגעות נבדקות מול הקיבולת לפני השירות. נשמרות שתי תכונות: waiting נשאר בין 0 לקיבולת, וסך ההגעות שווה לסך המטופלים ועוד נדחים ועוד ממתינים בסוף.",
        hints=["חלקו כל יום לשני עדכוני מצב נפרדים.", "המספר שמקבלים לתור מוגבל במספר המקומות הפנויים.", "בדקו מאזן כולל בין הגעות, טיפול, דחייה והמתנה."],
        mistakes=["ביצוע השירות לפני בדיקת הקיבולת משנה את הדרישות.", "חישוב דחיות בלי לצבור אותן לכל הימים.", "שימוש בקיבולת היומית גם כאשר בתור פחות ממתינים."],
        rubric=[{"criterion":"מודל האירועים והסבר סדר הפעולות","weight":20},{"criterion":"קבלה ודחייה בהתאם לקיבולת","weight":25},{"criterion":"שירות ועדכון התור ללא יתרה שלילית","weight":25},{"criterion":"בדיקת המאזן ומקרי הקצה","weight":20},{"criterion":"פלט וארגון ברור","weight":10}],
        tests=[("simulation",f"assert completed == {done!r}\nassert rejected == {rejected}\nassert waiting == {waiting}\nassert 0 <= waiting <= capacity\nassert arrivals == {arrivals!r}\nassert service == {service!r}"),
               ("conservation",f"assert {sum(arrivals)} == {sum(done)} + rejected + waiting")])


@family("arithmetic_precedence_choice", "arithmetic", ["variables", "output"], 2, 8, ("mcq",))
def arithmetic_precedence_choice(rng):
    first,second,factor=rng.randint(3,7),rng.randint(8,12),rng.randint(3,5)
    result=first+second*factor
    distractors=[(first+second)*factor,first+second+factor,first*second+factor]
    values=[result]
    for value in distractors:
        if value not in values: values.append(value)
    filler=result+1
    while len(values)<4:
        if filler not in values: values.append(filler)
        filler+=1
    rng.shuffle(values);choices=[str(x) for x in values];code=f"first = {first}\nsecond = {second}\nfactor = {factor}\nresult = first + second * factor\nprint(result)"
    return dict(title="קדימות פעולות ללא סוגריים",
        context="בחרו את הפלט הנכון.",question="מה יודפס על ידי התוכנית? בחרו תשובה אחת והסבירו את סדר החישוב.",
        given_code=code,code=code,answer=str(result),expected_stdout=f"{result}\n",
        choices=choices,correct_choice=choices.index(str(result)),explanation="כפל מחושב לפני חיבור. כתיבת ההשמות בשורות נפרדות אינה משנה את קדימות הפעולות בביטוי האחרון.",
        hints=["זהו תחילה את הפעולה בעלת הקדימות הגבוהה.", "חשבו את מכפלת second ו־factor.", "רק אחר כך הוסיפו first."],
        mistakes=["חישוב משמאל לימין בלי להתחשב בקדימות.", "הכפלת first במקום second."],
        tests=[("value",f"assert result == {result}")])


@family("functions_print_return_choice", "functions", ["arithmetic", "variables", "output"], 3, 11, ("mcq",))
def functions_print_return_choice(rng):
    value,bonus=rng.randint(2,9),rng.randint(2,5);total=value+bonus
    code=f"def announce(number):\n    print(number + {bonus})\n\nresult = announce({value})\nprint(result)"
    correct=f"{total}\nNone"
    choices=[correct,str(total),f"None\n{total}",f"{total}\n{total}"];rng.shuffle(choices)
    return dict(title="הדפסה לעומת ערך מוחזר",
        context="בחרו את הפלט המדויק, שורה אחר שורה.",question="מהו הפלט המלא של התוכנית? בחרו תשובה אחת והסבירו מהו הערך של result.",
        given_code=code,code=code,answer=correct,expected_stdout=correct+"\n",choices=choices,correct_choice=choices.index(correct),
        explanation="announce מדפיסה את הסכום, אך אין בה return עם ערך. לכן הקריאה מחזירה None, שנשמר ב־result ומודפס בשורה השנייה.",
        hints=["עקבו בנפרד אחרי מה שמופיע על המסך ואחרי מה שחוזר לקורא.", "האם יש return בגוף הפונקציה?", "print עצמה אינה קובעת את ערך החזרה של announce."],
        mistakes=["הנחה שמה שהודפס הוא בהכרח ערך החזרה.", "התעלמות מהדפסה שמתרחשת בתוך הפונקציה."],
        tests=[("return_value","assert result is None")])


@family("algorithms_triangular_work", "algorithms", ["nested_loops", "for", "arithmetic", "variables", "output"], 3, 16, ("explain",))
def algorithms_triangular_work(rng):
    n=rng.randint(5,12);result=n*(n+1)//2
    code=f"n = {n}\ncount = 0\nfor row in range(n):\n    for column in range(row + 1):\n        count = count + 1\nprint(count)"
    return dict(title="כמות עבודה בלולאה משולשת",
        context="נתחו את מספר העדכונים של count.",
        question=f"עבור התוכנית הנתונה, כמה פעמים בדיוק מתבצעת השורה count = count + 1 כאשר n={n}? כתבו גם נוסחה לכל n שלם לא שלילי ונתחו סיבוכיות זמן וזיכרון נוסף במודל פעולות חשבון בעלות יחידה. נמקו מדוע הלולאה הפנימית המשתנה אינה הופכת את הזמן לליניארי.",
        given_code=code,code=code,answer=f"במקרה הנתון: {result} עדכונים. לכל n: n(n+1)/2. זמן Θ(n²) וזיכרון נוסף Θ(1) במודל יחידת־עלות.",expected_stdout=f"{result}\n",
        explanation="אורכי הלולאה הפנימית הם 1,2,...,n. סכום הסדרה הוא n(n+1)/2; האיבר הריבועי קובע את סדר הגודל. אין אוסף בגודל התלוי ב־n. ניתוח ביטים של מספרים שלמים אינו כלול במודל זה.",
        hints=["כתבו את מספר האיטרציות בכל אחת מהשורות הראשונות.", "סכמו את הסדרה במקום להכפיל בטעות ב־n בכל שורה.", "הבחינו בין נוסחה מדויקת לבין סדר גודל."],
        mistakes=["טענה שהזמן O(n) כי גבול הלולאה הפנימית משתנה.", "טענה שהזיכרון O(n²) רק בגלל כמות האיטרציות."],
        tests=[("count",f"assert count == {result}")])


@family("mutability_parameter_effect", "mutability", ["functions", "lists", "variables", "output"], 3, 15, ("explain",))
def mutability_parameter_effect(rng):
    initial=rng.randint(2,8);added=rng.randint(9,15)
    code=f"def revise(values):\n    values.append({added})\n    values = [0]\n    return values\n\noriginal = [{initial}]\nreturned = revise(original)\nprint(original)\nprint(returned)"
    expected=f"{[initial,added]!r}\n[0]\n"
    return dict(title="שינוי אובייקט לעומת קישור מקומי",
        context="נתחו את השפעת פעולות הפונקציה על רשימת הקורא.",
        question="הסבירו מדוע append משנה את original אצל הקורא, אך ההשמה values = [0] אינה מחליפה אותה. ציינו את תוכן original ואת returned בסיום, והאם הן אותו אובייקט. יש להבחין בין שינוי רשימה לבין קישור שם מקומי.",
        given_code=code,code=code,answer=f"original היא {[initial,added]!r}, returned היא [0], והן שני אובייקטים שונים. append שינתה את האובייקט המשותף; ההשמה שינתה רק את ההפניה המקומית values.",expected_stdout=expected,
        explanation="הפרמטר values מתחיל כהפניה לאותה רשימה כמו original. פעולה המשנה את הרשימה נראית מכל ההפניות. השמה לשם values בוחרת אובייקט חדש עבור השם המקומי בלבד.",
        hints=["סמנו מהו האובייקט שאליו כל שם מפנה בכניסה.", "append אינה יוצרת כאן רשימה חדשה.", "ההשמה השנייה מחליפה את ההפניה המקומית בלבד."],
        mistakes=["תיאור ההתנהגות כ'העברה לפי הפניה' בלי להבחין בין השמה לשם לשינוי אובייקט.", "הנחה ש־return משנה בעצמו את רשימת הקורא."],
        tests=[("objects",f"assert original == {[initial,added]!r}\nassert returned == [0]\nassert original is not returned")])


@family("matrices_row_spread", "matrices", ["lists", "nested_loops", "for", "conditions", "arithmetic", "output"], 3, 18)
def matrices_row_spread(rng):
    matrix=[[rng.randint(-3,9) for _ in range(4)] for _ in range(3)]
    expected=[max(row)-min(row) for row in matrix]
    return dict(title="טווח מדידות בכל שורה",
        context=f"נתונה matrix={matrix!r}. כל שורה היא רשימה לא ריקה של מדידות. בנו spreads, שבה כל איבר הוא ההפרש בין המדידה הגדולה לקטנה באותה שורה. השתמשו בלולאות ותנאים בלבד, ללא פונקציות שאתם מגדירים, ללא min/max, ללא מיון ובלי לשנות matrix. מטריצה חיצונית ריקה צריכה להניב []. הדפיסו spreads.",
        code=f"matrix = {matrix!r}\nspreads = []\nfor row in matrix:\n    lowest = row[0]\n    highest = row[0]\n    for value in row:\n        if value < lowest:\n            lowest = value\n        if value > highest:\n            highest = value\n    spreads.append(highest - lowest)\nprint(spreads)",answer=f"{expected!r}\n",
        explanation="בכל שורה מאתחלים מינימום ומקסימום לערך אמיתי מהשורה, ולא לאפס. הלולאה הפנימית מעדכנת את שני הגבולות, והחיצונית מוסיפה תוצאה אחת לכל שורה.",
        hints=["המינימום והמקסימום מתאפסים מחדש בתחילת כל שורה.", "אתחול מהאיבר הראשון עובד גם כאשר כל הערכים שליליים.", "הוסיפו ל־spreads רק לאחר סיום הסריקה של השורה."],
        mistakes=["אתחול הגבולות ל־0 שגוי בשורות שאין בהן 0.", "הוספת תוצאה לכל תא במקום לכל שורה.", "שכחת איפוס הגבולות במעבר לשורה הבאה."],
        tests=[("row_spreads",f"assert spreads == {expected!r}\nassert matrix == {matrix!r}\nassert len(spreads) == len(matrix)")])


# A concrete alternative method per family. These are teacher notes, not a claim
# that every method is equally efficient or allowed in every teaching profile.
ALTERNATIVES.update({
    "output_badge": ["אפשר להדפיס את השורה הראשונה כמחרוזת מילולית אחת הכוללת את המפרידים, ואז לבצע print נפרד ל־GO. זה מתאים כאשר המספר הוא נתון קבוע, כפי שהוא בשאלה."],
    "output_ribbon": ["אפשר להשאיר את end בקריאה הראשונה, ובקריאה השנייה להדפיס את המחרוזת A/B בשלמותה בלי sep. כך עדיין משתמשים בדיוק בשלוש קריאות print."],
    "variables_rotation": ["אפשר לשמור דווקא את first במשתנה עזר, להציב first=third, אחר כך third=second, ולבסוף second=temporary. סדר העדכונים שונה אך נשמר אותו מחזור."],
    "variables_snapshot": ["אפשר לשמור את הערך ההתחלתי במשתנה original ולחשב ממנו בנפרד את saved ואת balance. כך אין תלות בסדר שני החישובים."],
    "arithmetic_crates": ["עבור items לא שלילי ו־capacity חיובי, הביטוי -(-items // capacity) נותן אותה תקרה באמצעות עיגול החלוקה השלמה של מספר שלילי כלפי מטה."],
    "arithmetic_clock": ["אפשר לחשב שעה ישירות כ־(total // 60) % 24 ודקות כ־total % 60, בלי משתנה remaining. מספר הימים נשאר total // 1440."],
    "input_measurements": ["אפשר לקלוט תחילה שתי מחרוזות בשם first_text ו־second_text, ורק בשלב חישוב difference להמיר כל אחת ב־int. כך שלב הקלט נפרד מההמרה."],
    "input_shipping": ["אפשר לשמור את מכפלת הכמות במחיר במשתנה subtotal, ואז להוסיף את המשלוח במשתנה total. החלוקה לשני חישובים מקלה לבדוק שהמשלוח נוסף פעם אחת."],
    "conditions_overlap": ["אפשר להתחיל בבדיקת היעדר חפיפה: end_a<=start_b או end_b<=start_a נותנים 0. רק במקרה האחר בוחרים בתנאים את ההתחלה המאוחרת והסיום המוקדם."],
    "conditions_priority": ["אפשר לאתחל status ל־RUN, לעדכן ל־CHARGE כאשר הסוללה נמוכה, ובסוף לעדכן ל־STOP כשהטמפרטורה גבוהה. במקרה זה סדר העדכונים עצמו מקיים את העדיפות."],
    "conditions_exactly_one": ["אפשר לפצל בתנאים מקוננים לפי manager: אם הוא True, שני האחרים חייבים להיות False; אחרת יש לבחור בדיוק אחד מבין tutor ו־coordinator."],
    "while_charging": ["אם אין חובה להשתמש בלולאה, עבור היעד הגבוה מהמצב ההתחלתי אפשר לחשב מספר סבבים בתקרת החלוקה: (target-level+step-1)//step. במקרה הכללי יש לטפל גם במצב שבו היעד כבר הושג."],
    "while_batch_checksum": ["אפשר לבדוק אם שארית remaining בחלוקה ל־2 היא אפס לפני שמסירים את הספרה. זוגיות המספר שנותר היא זוגיות ספרת האחדות שלו; עדיין חייבים להסיר ספרה בכל סיבוב."],
    "for_selective_total": ["להשוואה לאחר הפתרון, אפשר לדלג ישירות בין תחנות מתאימות באמצעות range(1, limit+1, divisor), ולסכם בלי if. השיטה מנצלת את המבנה המחזורי של השארית, אך אינה תשובה לדרישת השאלה לשלב תנאי בלולאה."],
    "for_alternating_cost": ["ללא דרישת for אפשר לספור (length+1)//2 מיקומים אי־זוגיים ו־length//2 מיקומים זוגיים, ואז להכפיל במחירים ולחבר."],
    "strings_splice": ["אפשר לשמור תחילה prefix=text[:5] ו־suffix=text[8:] בשני משתנים, ולחבר אותם עם המקטע החדש. גבולות החיתוך נעשים גלויים לבדיקה."],
    "strings_word_edges": ["אפשר לבדוק תחילה אם האינדקס הוא קצה, וב־elif לבדוק התחלקות ב־3. כך תנאים נפרדים עדיין מוסיפים כל מיקום פעם אחת בלבד."],
    "lists_crossings": ["אפשר לשמור דגל below עבור המדידה הקודמת ולעדכן אותו אחרי כל מדידה. כאשר below היה True והמדידה החדשה לפחות הסף, מוסיפים חציה. יש לטפל בנפרד במדידה הראשונה."],
    "lists_partition_copy": ["אפשר בסריקה אחת לבנות negatives ו־others, ואז לחבר את שתי הרשימות. זו עדיין חלוקה יציבה ובזמן ליניארי, עם שתי רשימות עזר במקום שתי סריקות."],
    "nested_coordinate_pairs": ["אפשר להחליף את סדר הלולאות: לסרוק קודם עמודות ואז שורות, ולהפעיל את אותו תנאי. כל זוג אינדקסים עדיין נבדק פעם אחת."],
    "nested_triangle_signal": ["אפשר לבחור בלולאה הפנימית רק עמודות באותה זוגיות של row, בקפיצות של 2. כך נמנעים מבדיקת הזוגיות בכל תא; יש לקבוע בנפרד את העמודה הראשונה לכל שורה."],
    "functions_capped_transfer": ["אפשר להתחיל בתוצאה 0, לעדכן אותה רק אם שני הפרמטרים אינם שליליים, ולהשתמש ב־return יחיד בסוף. הענפים צריכים עדיין להבחין בין בקשה בתוך היתרה לבקשה גדולה ממנה."],
    "functions_alarm_streak": ["אפשר לשמור את אינדקס הערך האחרון שהיה מתחת לסף. לכל ערך מתאים, ההפרש בין האינדקס הנוכחי לבין אותו אינדקס נותן את אורך הרצף הנוכחי, וממנו מעדכנים שיא."],
    "recursion_palindrome_interval": ["אם נלמדו לולאות, אפשר להחזיק שני אינדקסים ולעדכנם בתוך while עד שהם נפגשים או עד שנמצא הבדל. הזמן נשאר ליניארי והזיכרון הנוסף קבוע, אך זו אינה תשובה לדרישת הרקורסיה המקורית."],
    "tuples_record_unpack": ["אפשר לקרוא record[0], record[1], record[2] בנפרד. זו דרך חישוב מקבילה, אך כדי לקיים את דרישת הפירוק בהשמה אחת יש להעדיף unpacking."],
    "dicts_reconcile": ["אפשר לבנות מילון ריק, להעתיק אליו את current בסריקה ראשונה, ואז לצבור incoming בסריקה שנייה. כך התהליך מפורש גם ללא copy."],
    "sets_exact_participation": ["אפשר לבטא הפרש סימטרי באמצעות (a-b) | (b-a), ואחר כך לחסר c. כל אחד משני ההפרשים מתאר את משתתפי צד אחד בלבד."],
    "comprehensions_distance_filter": ["אפשר להחליף את התנאי בשקול לו: not(-limit <= value <= limit). הסינון עדיין נעשה על הערך המקורי לפני הריבוע."],
    "lambda_rank_records": ["אפשר לבצע מיון יציב כפול: תחילה לפי שם עולה, ואז לפי ניקוד יורד בלבד. יציבות sorted שומרת את סדר השמות בתוך קבוצות ניקוד שווה."],
    "scope_closure_counter": ["אפשר לנתח את הסגירה באמצעות תא מצב נפרד לכל קריאה ל־make_counter, ולעקוב רק אחרי התא שאליו advance מפנה. זה מסביר מדוע שני מונים אינם משתפים ערכים בלי להזדקק להרצת הקוד."],
    "advanced_arguments_score": ["אפשר לעבור על adjustments.values() במקום על המפתחות. הסכימה נשארת זהה, אך אין צורך בגישה נוספת דרך adjustments[name]."],
    "mutability_nested_alias": ["אפשר לצייר גרף הפניות: שני עצמים חיצוניים מצביעים בתחילה לאותם עצמים פנימיים. סמן נפרד לפעולת append וסמן להחלפת ההפניה ממחישים מדוע השינויים משפיעים אחרת."],
    "matrices_prefix_columns": ["אפשר לסרוק לפי עמודות, לשמור running לכל עמודה ולמלא מראש מטריצת תוצאה חדשה. זמן יצירת השורות והחישוב הוא O(rows+rows*columns), גם כאשר קיימות שורות ריקות; התלות בסכום הקודם מיוצגת במשתנה."],
    "modules_common_cycle": ["אם נלמדו while, אפשר להוסיף בכל פעם first_period למועמד עד שהוא מתחלק ב־second_period. זו בדיקה קונסטרוקטיבית של התוצאה, אך עלולה לדרוש הרבה יותר צעדים מהנוסחה עם gcd."],
    "files_numeric_stream": ["אפשר לקרוא את כל הטקסט, לפצל לשורות באמצעות splitlines ולסכום לאחר ניקוי. הדבר פשוט לקובץ קטן, אך דורש זיכרון לכל התוכן במקום מעבר שורה־שורה."],
    "exceptions_nonnegative_parse": ["אפשר לשים את בדיקת value<0 בענף else של try/except. ענף else רץ רק אם ההמרה הצליחה, ומפריד בין כשל ההמרה לבין בדיקת התחום."],
    "oop_capacity_meter": ["אפשר לבדוק תחילה אם amount חיובי, אחר כך אם הוא לכל היותר capacity-used, ורק בענף ההצלחה לעדכן. זו חלופה בתנאים מקוננים לאותו עדכון אטומי."],
    "oop_temperature_range": ["אפשר לאתחל result=value, לעדכן אותו ל־low או ל־high לפי הצורך, ולהחזיר פעם אחת בסוף. אין צורך לשנות שום תכונה של העצם."],
    "inheritance_processing_fee": ["אפשר לממש את כלל ההנחה בהרכבה של עצם ProcessingPlan בתוך עצם אחר. כך מפרידים אחריות בלי ירושה, אך זו חלופה תכנונית ואינה ממלאת את דרישת הירושה בשאלה."],
    "advanced_oop_nonnegative_descriptor": ["אפשר לבנות property במפורש באמצעות פונקציות get_quantity ו־set_quantity וקריאה ל־property, במקום תחביר decorators. בשתי הצורות האימות נעשה לפני עדכון _quantity."],
    "iterators_bounded_steps": ["להשוואה בלבד, אם נלמדו פונקציות יוצרות ו־yield, אפשר לממש את אותו רצף ב־generator. הוא חוסך מתודות מצב מפורשות, אך אינו ממלא את דרישת השאלה לממש StepIterator. עדיין יש לשמור על עצירה לפני stop ועל חד־פעמיות."],
    "builtins_parallel_quality": ["אפשר לחשב passed ישירות כ־all(actual>=target for actual,target in zip(observed,targets)) אם נלמדו generator expressions. הדבר חוסך רשימת דגלים, אך בשאלה הנוכחית עדיין נדרש לבנות flags לצורך הדפסתה."],
    "numpy_masked_columns": ["אפשר להמיר את מסכת השורות לוקטור עמודה, להכפיל בה את data ולסכם לפי axis=0. זו שיטה וקטורית נוספת, אך היא יוצרת מערך ביניים בגודל data."],
    "numpy_broadcast_center": ["אפשר להשתמש ב־mean(axis=0, keepdims=True), כך שהממוצעים יהיו בצורה (1,columns). השידור לאותן שורות נשאר תקין, והצורה המפורשת מקלה להסביר את התאמת הממדים."],
    "numpy_random_repeatable_trials": ["להשוואה בלבד, אפשר לשחזר באמצעות שמירת מצב ה־bit_generator והחזרתו לפני הקריאה החוזרת. זה שימושי לשחזור קטע בניסוי ארוך, אך אינו ממלא את הדרישה ליצור Generator חדש עם אותו seed, ומחייב ניהול מדויק של המצב וגרסת הסביבה."],
    "numpy_ufunc_guarded_divide": ["להשוואה בלבד, אפשר לאתחל rates לאפס ואז להציב רק באינדקסי המסכה: rates[mask]=counts[mask]/seconds[mask]. החלוקה מתבצעת רק על מכנים תקינים, אך דרך זו אינה ממלאת את הדרישה לתרגל np.divide עם out ו־where."],
    "pandas_group_approved": ["אפשר לשמור ב־aggregated את groupby(...).agg(total_hours=('hours','sum')) אחרי הסינון, ואז להגדיר totals=aggregated['total_hours']. הבחירה האחרונה מחזירה Series כנדרש, ולכן totals.to_dict() נשאר מילון שטוח."],
    "pandas_merge_missing_category": ["להשוואה בלבד, כאשר מפתח הקטלוג ייחודי, אפשר לבנות Series ממופתח לפי product ולהשתמש ב־orders['product'].map. יש לאמת ייחודיות ולטפל בחסרים; זו חלופה רעיונית שאינה ממלאת את דרישת השאלה להשתמש ב־merge עם validate."],
    "pandas_missing_fill_column": ["אפשר ליצור את העותק באמצעות assign עם ביטוי fillna על score. כך הביטוי מתאר במפורש את העמודה המוחלפת והמקור נשאר ללא שינוי."],
    "matplotlib_line_labels": ["אפשר לקבוע xlabel, ylabel ו־title בקריאה אחת ל־ax.set במקום בשלוש מתודות. הנתונים ואובייקט Axes נשארים זהים."],
    "matplotlib_compare_panels": ["להשוואה בלבד, אפשר לחשב גבול y עליון משותף ולהחיל ax.set_ylim על שני הלוחות. התוצאה החזותית יכולה להיות זהה, אך דרך זו אינה ממלאת את הדרישה ל־sharey=True, ויש לעדכן את שני הטווחים בכל שינוי."],
    "seaborn_heatmap_counts": ["להשוואה בלבד, אפשר ליצור מפה עם Matplotlib imshow ולהוסיף טקסט לכל תא בלולאות. הדבר נותן שליטה מלאה אך דורש יותר קוד, ואינו ממלא את דרישת השאלה להשתמש ב־sns.heatmap."],
    "algorithms_linear_merge": ["אפשר להשוות את השיטה הליניארית למיזוג באמצעות מיון של left+right לאחר שנלמד sorted. מיון הוא חלופה פשוטה אך אינו עומד בחסם הליניארי הנדרש; הוא שימושי כאורקל בדיקה קטן."],
    "algorithms_shortest_route_count": ["אפשר לבצע שני שלבים: BFS לחישוב מרחקים בלבד, ואז לספור דרכים בסדר שכבות בעזרת קשתות שמעלות את המרחק בדיוק ב־1. ההפרדה מקלה להוכיח נכונות ושומרת זמן O(V+E) במודל שנקבע."],
    "projects_service_queue": ["אפשר לחשב בתחילת יום total_waiting=waiting+arrivals[day], לגזור ממנו את החריגה מעל capacity ולעדכן waiting לקיבולת אם צריך. אחרי הגבלה זו מבצעים שירות. זו אותה מדיניות בסדר חישוב מעט שונה."],
    "arithmetic_precedence_choice": ["אפשר להוסיף על הנייר סוגריים שמפורשים לפי הקדימות: first + (second*factor), ורק אז להציב מספרים. כך נשללת חלופת הסכום־לפני־הכפל."],
    "functions_print_return_choice": ["אפשר לבנות שני טורים נפרדים: טור 'פלט למסך' וטור 'ערך מוחזר'. מילוי הטורים לכל קריאה מונע את הערבוב בין print לבין return."],
    "algorithms_triangular_work": ["אפשר לספור זוגות אינדקסים (row,column) בחלק המשולש של ריבוע n×n, או להשתמש בזיווג סכומים 1+n, 2+(n-1). שתי הדרכים נותנות n(n+1)/2."],
    "mutability_parameter_effect": ["אפשר להמחיש עם שתי הפניות לאותה רשימה בתחילת הקריאה, ואז לפצל את ההפניה המקומית לאחר ההשמה. תרשים העצמים מסביר את ההבדל בין mutation לבין rebinding."],
    "matrices_row_spread": ["אפשר לבצע לכל שורה שתי סריקות נפרדות: אחת למציאת הקטן ואחת לגדול. זה פחות חסכוני במספר המעברים, אך עדיין זמן ליניארי באורך השורה וקל יותר למעקב ראשוני."],
})
