<div dir="rtl">

# פתרון מבחן דוגמה 029

[חזרה למבחן](exam_029.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מחפשים מחלקים אמיתיים רק עד למחצית המספר.

מחלקים את תחום החיפוש לשניים בכל קריאה רקורסיבית כדי להקטין את עומק המחסנית, ובכל תחום המכיל מספר אחד בודקים אם הוא מחלק.

### קוד הפתרון

<div dir="ltr">

```python
def sum_proper_divisors(num):
    def scan(left, right):
        if left > right:
            return 0
        if left == right:
            return left if num % left == 0 else 0
        mid = (left + right) // 2
        return scan(left, mid) + scan(mid + 1, right)

    return scan(1, num // 2)
```

</div>

---

## שאלה 2: מחרוזות ואימות סיסמה

### דרך הפתרון

בודקים כל דרישה בנפרד ומוסיפים את קוד השגיאה לפי הסדר שהוגדר במבחן.

שלושה תווים זהים ברצף מספיקים כדי לסמן את בעיית החזרות.

### קוד הפתרון

<div dir="ltr">

```python
def password_issues(password):
    issues = []
    special = "!@#$"
    if len(password) < 8:
        issues.append("LENGTH")
    if not any(c.isupper() for c in password):
        issues.append("UPPER")
    if not any(c.islower() for c in password):
        issues.append("LOWER")
    if not any(c.isdigit() for c in password):
        issues.append("DIGIT")
    if not any(c in special for c in password):
        issues.append("SPECIAL")
    if any(not c.isalnum() and c not in special for c in password):
        issues.append("INVALID_CHAR")
    if any(password[i] == password[i + 1] == password[i + 2]
           for i in range(len(password) - 2)):
        issues.append("REPEAT")
    return issues
```

</div>

---

## שאלה 3: רשימות וזמן המתנה למדידה גבוהה יותר

### דרך הפתרון

עוברים מהיום הנבדק קדימה ומחזירים את המרחק עד למדידה הראשונה הגבוהה ממש.

בדוח מחשבים את ההמתנה לכל יום, מוצאים את השיא ומחזירים את כל האינדקסים שהגיעו אליו.

### קוד הפתרון

<div dir="ltr">

```python
def days_until_warmer(temperatures, index):
    for i in range(index + 1, len(temperatures)):
        if temperatures[i] > temperatures[index]:
            return i - index
    return 0


def warming_wait_report(temperatures):
    waits = [days_until_warmer(temperatures, i) for i in range(len(temperatures))]
    longest = max(waits, default=0)
    indices = [i for i in range(len(waits)) if longest > 0 and waits[i] == longest]
    return waits, indices
```

</div>

---

## שאלה 4: מבני נתונים ומעקב נוכחות באירועים

### דרך הפתרון

לכל משתתף אוספים מזהי הרצאות ייחודיים לפי סדר רישומם.

בארגון שומרים תחילה את הרצאות המשתתף הראשון ומסננים אותן לפי הרצאות כל משתתף נוסף.

### קוד הפתרון

<div dir="ltr">

```python
def lectures_attended(participants, entries, participant_id):
    if not any(p["id"] == participant_id for p in participants):
        return []
    result = []
    seen = set()
    for entry in entries:
        if entry["participant_id"] == participant_id:
            lecture = entry["lecture_id"]
            if lecture not in seen:
                seen.add(lecture)
                result.append(lecture)
    return result


def organization_common_lectures(participants, entries):
    result = {}
    for participant in participants:
        org = participant["org"]
        attended = lectures_attended(participants, entries, participant["id"])
        if org not in result:
            result[org] = attended
        else:
            result[org] = [i for i in result[org] if i in attended]
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (sum_proper_divisors(6)) == (6), "sum_proper_divisors example 1"
    assert (sum_proper_divisors(12)) == (16), "sum_proper_divisors example 2"
    assert (sum_proper_divisors(25)) == (6), "sum_proper_divisors example 3"
    assert (sum_proper_divisors(17)) == (1), "sum_proper_divisors example 4"
    assert (sum_proper_divisors(1)) == (0), "sum_proper_divisors example 5"
    assert (password_issues("Abc12!xy")) == ([]), "password_issues example 6"
    assert (password_issues("abc")) == (["LENGTH", "UPPER", "DIGIT", "SPECIAL"]), "password_issues example 7"
    assert (password_issues("AAAaaa12!")) == (["REPEAT"]), "password_issues example 8"
    assert (password_issues("Abc12! x")) == (["INVALID_CHAR"]), "password_issues example 9"
    assert (password_issues("ABC12345")) == (["LOWER", "SPECIAL"]), "password_issues example 10"
    assert (password_issues("")) == (["LENGTH", "UPPER", "LOWER", "DIGIT", "SPECIAL"]), "password_issues example 11"
    temperatures = [20, 23, 21, 21, 25, 22, 26]
    assert (days_until_warmer(temperatures, 0)) == (1), "days_until_warmer example 12"
    assert (days_until_warmer(temperatures, 1)) == (3), "days_until_warmer example 13"
    assert (days_until_warmer(temperatures, 2)) == (2), "days_until_warmer example 14"
    assert (days_until_warmer(temperatures, 4)) == (2), "days_until_warmer example 15"
    assert (days_until_warmer(temperatures, 6)) == (0), "days_until_warmer example 16"
    assert (days_until_warmer([5, 5, 5], 0)) == (0), "days_until_warmer example 17"
    assert (warming_wait_report(temperatures)) == (([1, 3, 2, 1, 2, 1, 0], [1])), "warming_wait_report example 18"
    assert (warming_wait_report([1, 3, 1, 3])) == (([1, 0, 1, 0], [0, 2])), "warming_wait_report example 19"
    assert (warming_wait_report([5, 4, 3])) == (([0, 0, 0], [])), "warming_wait_report example 20"
    assert (warming_wait_report([])) == (([], [])), "warming_wait_report example 21"
    participants = [ {"id": 1, "name": "Dana", "org": "Alpha"}, {"id": 2, "name": "Avi", "org": "Alpha"}, {"id": 3, "name": "Noa", "org": "Beta"}, {"id": 4, "name": "Eli", "org": "Gamma"} ]
    entries = [ {"participant_id": 1, "lecture_id": 101}, {"participant_id": 1, "lecture_id": 102}, {"participant_id": 1, "lecture_id": 101}, {"participant_id": 2, "lecture_id": 101}, {"participant_id": 2, "lecture_id": 103}, {"participant_id": 3, "lecture_id": 101}, {"participant_id": 3, "lecture_id": 102} ]
    assert (lectures_attended(participants, entries, 1)) == ([101, 102]), "lectures_attended example 22"
    assert (lectures_attended(participants, entries, 2)) == ([101, 103]), "lectures_attended example 23"
    assert (lectures_attended(participants, entries, 4)) == ([]), "lectures_attended example 24"
    assert (lectures_attended(participants, entries, 9)) == ([]), "lectures_attended example 25"
    assert (organization_common_lectures(participants, entries)) == ({"Alpha": [101], "Beta": [101, 102], "Gamma": []}), "organization_common_lectures example 26"
    assert (organization_common_lectures(participants, [])) == ({"Alpha": [], "Beta": [], "Gamma": []}), "organization_common_lectures example 27"
    assert (organization_common_lectures([], [])) == ({}), "organization_common_lectures example 28"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_029.md) | [כל המבחנים](README.md)

</div>
