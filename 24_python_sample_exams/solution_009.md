<div dir="rtl">

# פתרון מבחן דוגמה 009

[חזרה למבחן](exam_009.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

ספרת היחידות בבסיס 2 היא שארית החלוקה ב־2.

מחברים אותה לספירה של המספר לאחר חלוקה שלמה ב־2.

### קוד הפתרון

<div dir="ltr">

```python
def count_binary_ones(num):
    if num == 0:
        return 0
    return num % 2 + count_binary_ones(num // 2)
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

מפצלים את הקלט למקטעים ומפרידים את מספר החזרות מהתו.

אין להסיר רווחים מהתו עצמו.

### קוד הפתרון

<div dir="ltr">

```python
def decode_runs(encoded):
    if not encoded:
        return ""
    result = ""
    for part in encoded.split(";"):
        amount, char = part.split(":")
        result += char * int(amount)
    return result
```

</div>

---

## שאלה 3: רשימות ותקציב

### דרך הפתרון

מצטברים סכומים החל מאינדקס נתון כל עוד התקציב מאפשר.

בסעיף השני בודקים כל התחלה ומשנים את הבחירה רק כאשר נמצא רצף ארוך יותר.

### קוד הפתרון

<div dir="ltr">

```python
def affordable_length_from(prices, start, budget):
    total = 0
    i = start
    while i < len(prices) and total + prices[i] <= budget:
        total += prices[i]
        i += 1
    return i - start


def longest_affordable_segment(prices, budget):
    best_start = -1
    best_length = 0
    for i in range(len(prices)):
        length = affordable_length_from(prices, i, budget)
        if length > best_length:
            best_start = i
            best_length = length
    return best_start, best_length
```

</div>

---

## שאלה 4: מבני נתונים ורישום לקורסים

### דרך הפתרון

מאתרים את דרישות הקדם שהסטודנט לא השלים.

לאחר מכן בודקים לכל קורס אם הוא חדש עבור הסטודנט, אם דרישות הקדם הושלמו ואם נותר מקום.

### קוד הפתרון

<div dir="ltr">

```python
def missing_prerequisites(courses, students, student_id, course_id):
    student = next(s for s in students if s["id"] == student_id)
    course = next(c for c in courses if c["id"] == course_id)
    return [i for i in course["prerequisites"] if i not in student["completed"]]


def available_courses(courses, students, student_id):
    student = next((s for s in students if s["id"] == student_id), None)
    if student is None:
        return []
    result = []
    for course in courses:
        i = course["id"]
        enrolled = sum(i in s["enrolled"] for s in students)
        if i not in student["completed"] and i not in student["enrolled"]:
            if enrolled < course["capacity"]:
                if not missing_prerequisites(courses, students, student_id, i):
                    result.append(course["name"])
    return result
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert count_binary_ones(13) == 3
    assert count_binary_ones(8) == 1
    assert count_binary_ones(15) == 4
    assert count_binary_ones(0) == 0
    assert decode_runs("3:a;2:b;1:!") == "aaabb!"
    assert decode_runs("2:7;3: ;2:z") == "77   zz"
    assert decode_runs("12:x") == "xxxxxxxxxxxx"
    assert decode_runs("") == ""
    prices = [4, 2, 5, 1, 2, 3, 6]
    assert affordable_length_from(prices, 0, 6) == 2
    assert affordable_length_from(prices, 3, 6) == 3
    assert affordable_length_from(prices, 6, 5) == 0
    assert longest_affordable_segment(prices, 6) == (3, 3)
    assert longest_affordable_segment([2, 2, 2], 4) == (0, 2)
    assert longest_affordable_segment([], 10) == (-1, 0)
    assert longest_affordable_segment([1, 2], 0) == (-1, 0)
    courses = [{"id": 11, "name": "Python", "capacity": 3, "prerequisites": []}, {"id": 12, "name": "SQL", "capacity": 2, "prerequisites": [11]}, {"id": 13, "name": "Data", "capacity": 2, "prerequisites": [11, 12]}, {"id": 14, "name": "Web", "capacity": 1, "prerequisites": [11]}]
    students = [{"id": 1, "completed": [11], "enrolled": []}, {"id": 2, "completed": [11, 12], "enrolled": [13, 14]}, {"id": 3, "completed": [], "enrolled": [11]}]
    assert missing_prerequisites(courses, students, 1, 13) == [12]
    assert missing_prerequisites(courses, students, 3, 13) == [11, 12]
    assert missing_prerequisites(courses, students, 2, 13) == []
    assert available_courses(courses, students, 1) == ["SQL"]
    assert available_courses(courses, students, 2) == []
    assert available_courses(courses, students, 3) == []
    assert available_courses(courses, students, 9) == []
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_009.md) | [כל המבחנים](README.md)

</div>
