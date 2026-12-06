<div dir="rtl">

# פתרון מבחן דוגמה 011

[חזרה למבחן](exam_011.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בונים חזקה של 10 המתאימה לספרה השמאלית באמצעות רקורסיה.

משווים את שתי הספרות החיצוניות ומסירים אותן יחד, תוך שמירה על רוחב המספר כדי לטפל באפסים פנימיים.

### קוד הפתרון

<div dir="ltr">

```python
def is_digit_palindrome(num):
    def divisor(value):
        if value < 10:
            return 1
        return 10 * divisor(value // 10)

    def check(value, place):
        if place <= 1:
            return True
        if value // place != value % 10:
            return False
        return check((value % place) // 10, place // 100)

    return check(num, divisor(num))
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

שומרים רשימה של רכיבי הנתיב.

נקודה אינה משנה את הרשימה ושתי נקודות מסירות את הרכיב האחרון אם קיים.

לבסוף מחברים את הרכיבים עם לוכסנים.

### קוד הפתרון

<div dir="ltr">

```python
def normalize_absolute_path(path):
    folders = []
    for part in path.split("/"):
        if part == "..":
            if folders:
                folders.pop()
        elif part not in ("", "."):
            folders.append(part)
    return "/" + "/".join(folders)
```

</div>

---

## שאלה 3: אלגוריתמיקה ועומס במערכת

### דרך הפתרון

משימה נספרת כאשר הזמן נמצא בטווח שמתחיל בזמן ההתחלה ומסתיים לפני זמן הסיום.

עומס מרבי יכול להיווצר רק בזמן התחלת משימה, ולכן אין צורך לבדוק את כל הדקות.

### קוד הפתרון

<div dir="ltr">

```python
def count_active_sessions(sessions, time):
    return sum(start <= time < end for start, end in sessions)


def peak_session_load(sessions):
    best = 0
    earliest = -1
    for start, end in sessions:
        count = count_active_sessions(sessions, start)
        if count > best or (count == best and start < earliest):
            best = count
            earliest = start
    return best, earliest
```

</div>

---

## שאלה 4: מבני נתונים וחישוב ציונים

### דרך הפתרון

שומרים לכל מטלה את הניסיון בעל הציון הגבוה ביותר ומכפילים במשקל המטלה.

בסעיף השני ממיינים את התלמידים שעברו את הסף לפי ציונם, תוך שמירה על הסדר המקורי בשוויון.

### קוד הפתרון

<div dir="ltr">

```python
def weighted_final_grade(assignments, students, student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student is None:
        return -1
    best = {}
    for assignment_id, grade in student["attempts"]:
        best[assignment_id] = max(best.get(assignment_id, 0), grade)
    return sum(best.get(a["id"], 0) * a["weight"] for a in assignments) / 100


def honor_roll(assignments, students, minimum_grade):
    result = []
    for student in students:
        grade = weighted_final_grade(assignments, students, student["id"])
        if grade >= minimum_grade:
            result.append((student["name"], grade))
    return sorted(result, key=lambda item: -item[1])
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert is_digit_palindrome(12321)
    assert is_digit_palindrome(1001)
    assert is_digit_palindrome(100001)
    assert not is_digit_palindrome(1021)
    assert not is_digit_palindrome(10)
    assert is_digit_palindrome(0)
    assert normalize_absolute_path("/home//dana/./docs/../images/") == "/home/dana/images"
    assert normalize_absolute_path("/../../a/b/..") == "/a"
    assert normalize_absolute_path("/a/../") == "/"
    assert normalize_absolute_path("/folder.v2/.../x") == "/folder.v2/.../x"
    assert normalize_absolute_path("/") == "/"
    sessions = [(10, 15), (3, 12), (8, 10), (10, 20), (14, 18)]
    assert count_active_sessions(sessions, 10) == 3
    assert count_active_sessions(sessions, 15) == 2
    assert count_active_sessions(sessions, 20) == 0
    assert peak_session_load(sessions) == (3, 10)
    assert peak_session_load([(5, 8), (1, 3)]) == (1, 1)
    assert peak_session_load([(1, 2), (2, 3)]) == (1, 1)
    assert peak_session_load([]) == (0, -1)
    assignments = [{"id": 1, "weight": 30}, {"id": 2, "weight": 30}, {"id": 3, "weight": 40}]
    students = [{"id": 11, "name": "Avi", "attempts": [(1, 70), (1, 90), (2, 80), (3, 100)]}, {"id": 12, "name": "Dana", "attempts": [(1, 100), (2, 90), (3, 85)]}, {"id": 13, "name": "Noa", "attempts": [(1, 100), (2, 100)]}, {"id": 14, "name": "Ron", "attempts": []}]
    assert weighted_final_grade(assignments, students, 11) == 91
    assert weighted_final_grade(assignments, students, 12) == 91
    assert weighted_final_grade(assignments, students, 13) == 60
    assert weighted_final_grade(assignments, students, 14) == 0
    assert weighted_final_grade(assignments, students, 99) == -1
    assert honor_roll(assignments, students, 90) == [("Avi", 91), ("Dana", 91)]
    assert honor_roll(assignments, students, 95) == []
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_011.md) | [כל המבחנים](README.md)

</div>
