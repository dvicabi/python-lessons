<div dir="rtl">

# פתרון מבחן דוגמה 033

[חזרה למבחן](exam_033.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מחשבים פעם אחת את סכום הרשימה ובודקים ברקורסיה את הסכום המצטבר בכל נקודת חיתוך אפשרית.

חיתוך לפני האיבר האחרון לכל היותר מבטיח ששני החלקים אינם ריקים.

### קוד הפתרון

<div dir="ltr">

```python
def has_equal_sum_partition(numbers):
    total = sum(numbers)

    def scan(i, left):
        if i >= len(numbers) - 1:
            return False
        left += numbers[i]
        if left * 2 == total:
            return True
        return scan(i + 1, left)

    return scan(0, 0)
```

</div>

---

## שאלה 2: מחרוזות וניקוי תגובות

### דרך הפתרון

משתמשים במונה עומק לסוגריים מרובעים.

כל תו רגיל מועתק רק כאשר העומק אפס, ולכן הערות פנימיות וחיצוניות מוסרות יחד.

### קוד הפתרון

<div dir="ltr">

```python
def remove_bracket_comments(text):
    result = []
    depth = 0
    for char in text:
        if char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
        elif depth == 0:
            result.append(char)
    return "".join(result)
```

</div>

---

## שאלה 3: רשימות וניהול חלונות זמן

### דרך הפתרון

סופרים אירועים החל מדקת ההתחלה ועד לפני סוף החלון.

בודקים רק התחלות המופיעות ברשימה ובשוויון בוחרים את הדקה המוקדמת ביותר.

### קוד הפתרון

<div dir="ltr">

```python
def count_events_in_window(events, start, length):
    return sum(start <= event < start + length for event in events)


def busiest_event_window(events, length):
    best_start = -1
    best_count = 0
    for start in set(events):
        count = count_events_in_window(events, start, length)
        if count > best_count or (count == best_count and start < best_start):
            best_start = start
            best_count = count
    return best_start, best_count
```

</div>

---

## שאלה 4: מבני נתונים וניהול קורסים

### דרך הפתרון

מאתרים את הציון הגבוה ביותר בקורס עבור התלמיד.

סורקים את הקורסים לפי סדרם ומסווגים כל קורס לפי הציון הקובע, תוך צבירת נקודות הזכות רק בקורסים שעבר.

### קוד הפתרון

<div dir="ltr">

```python
def best_exam_grade(attempts, student_id, course_id):
    best = None
    for attempt in attempts:
        if attempt["student_id"] == student_id and attempt["course_id"] == course_id:
            grade = attempt["grade"]
            if best is None or grade > best:
                best = grade
    return best


def student_credit_report(courses, attempts, student_id):
    credits = 0
    failed = []
    missing = []
    for course in courses:
        grade = best_exam_grade(attempts, student_id, course["id"])
        if grade is None:
            missing.append(course["name"])
        elif grade < course["passing"]:
            failed.append(course["name"])
        else:
            credits += course["credits"]
    return credits, failed, missing
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (has_equal_sum_partition([1, 2, 3])) == (True), "has_equal_sum_partition example 1"
    assert (has_equal_sum_partition([1, 2, 4])) == (False), "has_equal_sum_partition example 2"
    assert (has_equal_sum_partition([5, -2, 3])) == (True), "has_equal_sum_partition example 3"
    assert (has_equal_sum_partition([0, 0])) == (True), "has_equal_sum_partition example 4"
    assert (has_equal_sum_partition([3, -3, 2, -2])) == (True), "has_equal_sum_partition example 5"
    assert (has_equal_sum_partition([0])) == (False), "has_equal_sum_partition example 6"
    assert (has_equal_sum_partition([])) == (False), "has_equal_sum_partition example 7"
    assert (remove_bracket_comments("Hello [internal] world")) == ("Hello  world"), "remove_bracket_comments example 8"
    assert (remove_bracket_comments("A[x[y]z]B")) == ("AB"), "remove_bracket_comments example 9"
    assert (remove_bracket_comments("[first]Start[]End[last]")) == ("StartEnd"), "remove_bracket_comments example 10"
    assert (remove_bracket_comments("a(b)[c]d")) == ("a(b)d"), "remove_bracket_comments example 11"
    assert (remove_bracket_comments("[[hidden]]")) == (""), "remove_bracket_comments example 12"
    assert (remove_bracket_comments("")) == (""), "remove_bracket_comments example 13"
    events = [8, 2, 5, 2, 9, 10, 5]
    assert (count_events_in_window(events, 2, 4)) == (4), "count_events_in_window example 14"
    assert (count_events_in_window(events, 5, 4)) == (3), "count_events_in_window example 15"
    assert (count_events_in_window(events, 8, 3)) == (3), "count_events_in_window example 16"
    assert (count_events_in_window(events, 3, 2)) == (0), "count_events_in_window example 17"
    assert (count_events_in_window([], 0, 5)) == (0), "count_events_in_window example 18"
    assert (busiest_event_window(events, 4)) == ((2, 4)), "busiest_event_window example 19"
    assert (busiest_event_window(events, 6)) == ((5, 5)), "busiest_event_window example 20"
    assert (busiest_event_window([7, 1, 7, 1], 1)) == ((1, 2)), "busiest_event_window example 21"
    assert (busiest_event_window([4], 10)) == ((4, 1)), "busiest_event_window example 22"
    assert (busiest_event_window([], 3)) == ((-1, 0)), "busiest_event_window example 23"
    courses = [ {"id": 1, "name": "Python", "credits": 4, "passing": 60}, {"id": 2, "name": "SQL", "credits": 3, "passing": 65}, {"id": 3, "name": "Networks", "credits": 2, "passing": 60}, {"id": 4, "name": "Math", "credits": 5, "passing": 70} ]
    attempts = [ {"student_id": 101, "course_id": 1, "grade": 50}, {"student_id": 101, "course_id": 1, "grade": 80}, {"student_id": 101, "course_id": 2, "grade": 64}, {"student_id": 101, "course_id": 3, "grade": 90}, {"student_id": 102, "course_id": 2, "grade": 65}, {"student_id": 102, "course_id": 2, "grade": 55}, {"student_id": 102, "course_id": 4, "grade": 70} ]
    assert (best_exam_grade(attempts, 101, 1)) == (80), "best_exam_grade example 24"
    assert (best_exam_grade(attempts, 101, 2)) == (64), "best_exam_grade example 25"
    assert (best_exam_grade(attempts, 102, 2)) == (65), "best_exam_grade example 26"
    assert (best_exam_grade(attempts, 101, 4)) == (None), "best_exam_grade example 27"
    assert (best_exam_grade([], 101, 1)) == (None), "best_exam_grade example 28"
    assert (student_credit_report(courses, attempts, 101)) == ((6, ["SQL"], ["Math"])), "student_credit_report example 29"
    assert (student_credit_report(courses, attempts, 102)) == ((8, [], ["Python", "Networks"])), "student_credit_report example 30"
    assert (student_credit_report(courses, attempts, 999)) == ((0, [], ["Python", "SQL", "Networks", "Math"])), "student_credit_report example 31"
    assert (student_credit_report([], [], 101)) == ((0, [], [])), "student_credit_report example 32"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_033.md) | [כל המבחנים](README.md)

</div>
