<div dir="rtl">

# פתרון מבחן דוגמה 035

[חזרה למבחן](exam_035.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מקדמים את שני האינדקסים פנימה באמצעות קריאות רקורסיביות.

כאשר אחד מהם מצביע על רווח מדלגים רק עליו, ובכל זוג תווים רגילים בודקים שוויון מדויק.

### קוד הפתרון

<div dir="ltr">

```python
def is_space_ignored_palindrome(text):
    def scan(left, right):
        if left >= right:
            return True
        if text[left] == " ":
            return scan(left + 1, right)
        if text[right] == " ":
            return scan(left, right - 1)
        if text[left] != text[right]:
            return False
        return scan(left + 1, right - 1)

    return scan(0, len(text) - 1)
```

</div>

---

## שאלה 2: מחרוזות והשוואת שמות קבצים

### דרך הפתרון

מאתרים את הנקודה האחרונה בכל שם.

נקודה בתחילת השם בלבד או בסופו אינה יוצרת סיומת.

אחרת ממירים את הסיומת לאותיות קטנות ומוסיפים את שם הקובץ המקורי לקבוצה המתאימה.

### קוד הפתרון

<div dir="ltr">

```python
def group_files_by_extension(files):
    result = {}
    for name in files:
        index = name.rfind(".")
        extension = ""
        if 0 < index < len(name) - 1:
            extension = name[index + 1:].lower()
        result.setdefault(extension, []).append(name)
    return result
```

</div>

---

## שאלה 3: רשימות ומיון לפי דירוג יחסי

### דרך הפתרון

דירוג של מתחרה הוא אחד ועוד מספר התוצאות הגדולות ממש מתוצאתו.

שומרים במילון את אינדקסי המתחרים בכל דירוג ומחזירים את הקבוצות לפי דירוג עולה.

### קוד הפתרון

<div dir="ltr">

```python
def competition_rank(scores, index):
    return 1 + sum(score > scores[index] for score in scores)


def ranked_score_groups(scores):
    groups = {}
    for i in range(len(scores)):
        rank = competition_rank(scores, i)
        groups.setdefault(rank, []).append(i)
    return [(rank, groups[rank]) for rank in sorted(groups)]
```

</div>

---

## שאלה 4: מבני נתונים וניהול השאלת ציוד

### דרך הפתרון

השאלה פעילה ביום הנבדק רק אם התחילה עד אותו יום ולא הוחזרה עד סוף היום.

בודקים איחור רק עבור השאלות הפעילות, כאשר מספר הימים שחלפו גדול ממש מהמותר.

בדוח מרכזים את הזמינות ומסמנים סוגי ציוד באיחור.

### קוד הפתרון

<div dir="ltr">

```python
def equipment_status(equipment, loans, equipment_id, today):
    item = next((e for e in equipment if e["id"] == equipment_id), None)
    if item is None:
        return -1, -1
    active = 0
    late = 0
    for loan in loans:
        if loan["equipment_id"] == equipment_id and loan["start"] <= today:
            if loan["returned"] is None or loan["returned"] > today:
                active += 1
                if today - loan["start"] > item["max_days"]:
                    late += 1
    return item["total"] - active, late


def equipment_availability_report(equipment, loans, today):
    available = {}
    overdue = []
    for item in equipment:
        free, late = equipment_status(equipment, loans, item["id"], today)
        available[item["name"]] = free
        if late:
            overdue.append(item["name"])
    return available, overdue
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (is_space_ignored_palindrome("ab ba")) == (True), "is_space_ignored_palindrome example 1"
    assert (is_space_ignored_palindrome("a b c b a")) == (True), "is_space_ignored_palindrome example 2"
    assert (is_space_ignored_palindrome("ab ca")) == (False), "is_space_ignored_palindrome example 3"
    assert (is_space_ignored_palindrome("A a")) == (False), "is_space_ignored_palindrome example 4"
    assert (is_space_ignored_palindrome("  x ")) == (True), "is_space_ignored_palindrome example 5"
    assert (is_space_ignored_palindrome("   ")) == (True), "is_space_ignored_palindrome example 6"
    assert (is_space_ignored_palindrome("")) == (True), "is_space_ignored_palindrome example 7"
    assert (group_files_by_extension( ["a.TXT", "photo.jpg", ".config", "archive.tar.GZ", "b.txt", "readme", "x."] )) == ({ "txt": ["a.TXT", "b.txt"], "jpg": ["photo.jpg"], "": [".config", "readme", "x."], "gz": ["archive.tar.GZ"] }), "group_files_by_extension example 8"
    assert (group_files_by_extension([".env.local", "a.PY", "a.PY"])) == ({"local": [".env.local"], "py": ["a.PY", "a.PY"]}), "group_files_by_extension example 9"
    assert (group_files_by_extension([])) == ({}), "group_files_by_extension example 10"
    scores = [80, 100, 80, 90, 100, 60]
    assert (competition_rank(scores, 0)) == (4), "competition_rank example 11"
    assert (competition_rank(scores, 1)) == (1), "competition_rank example 12"
    assert (competition_rank(scores, 3)) == (3), "competition_rank example 13"
    assert (competition_rank(scores, 5)) == (6), "competition_rank example 14"
    assert (competition_rank([-7, -3, -7], 0)) == (2), "competition_rank example 15"
    assert (competition_rank([5], 0)) == (1), "competition_rank example 16"
    assert (ranked_score_groups(scores)) == ([(1, [1, 4]), (3, [3]), (4, [0, 2]), (6, [5])]), "ranked_score_groups example 17"
    assert (ranked_score_groups([7, 7, 7])) == ([(1, [0, 1, 2])]), "ranked_score_groups example 18"
    assert (ranked_score_groups([-4, -1, -4])) == ([(1, [1]), (2, [0, 2])]), "ranked_score_groups example 19"
    assert (ranked_score_groups([])) == ([]), "ranked_score_groups example 20"
    equipment = [ {"id": 1, "name": "Laptop", "total": 4, "max_days": 5}, {"id": 2, "name": "Camera", "total": 2, "max_days": 3}, {"id": 3, "name": "Projector", "total": 1, "max_days": 2} ]
    loans = [ {"equipment_id": 1, "borrower_id": 101, "start": 2, "returned": None}, {"equipment_id": 1, "borrower_id": 102, "start": 5, "returned": 8}, {"equipment_id": 1, "borrower_id": 103, "start": 9, "returned": None}, {"equipment_id": 2, "borrower_id": 101, "start": 6, "returned": None}, {"equipment_id": 2, "borrower_id": 104, "start": 12, "returned": None} ]
    assert (equipment_status(equipment, loans, 1, 7)) == ((2, 0)), "equipment_status example 21"
    assert (equipment_status(equipment, loans, 1, 10)) == ((2, 1)), "equipment_status example 22"
    assert (equipment_status(equipment, loans, 2, 10)) == ((1, 1)), "equipment_status example 23"
    assert (equipment_status(equipment, loans, 2, 12)) == ((0, 1)), "equipment_status example 24"
    assert (equipment_status(equipment, loans, 3, 10)) == ((1, 0)), "equipment_status example 25"
    assert (equipment_status(equipment, loans, 9, 10)) == ((-1, -1)), "equipment_status example 26"
    assert (equipment_availability_report(equipment, loans, 10)) == (({"Laptop": 2, "Camera": 1, "Projector": 1}, ["Laptop", "Camera"])), "equipment_availability_report example 27"
    assert (equipment_availability_report(equipment, loans, 12)) == (({"Laptop": 2, "Camera": 0, "Projector": 1}, ["Laptop", "Camera"])), "equipment_availability_report example 28"
    assert (equipment_availability_report(equipment, [], 10)) == (({"Laptop": 4, "Camera": 2, "Projector": 1}, [])), "equipment_availability_report example 29"
    assert (equipment_availability_report([], [], 10)) == (({}, [])), "equipment_availability_report example 30"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_035.md) | [כל המבחנים](README.md)

</div>
