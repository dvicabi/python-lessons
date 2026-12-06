<div dir="rtl">

# פתרון מבחן דוגמה 043

[חזרה למבחן](exam_043.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מוצאים ברקורסיה את הספרה הקטנה ביותר.

ברקורסיה נוספת בונים את המספר מהספרות שמשמאלה ומצרפים רק ספרות שאינן שוות למינימום.

### קוד הפתרון

<div dir="ltr">

```python
def remove_smallest_digits(num):
    def smallest(value):
        if value < 10:
            return value
        return min(value % 10, smallest(value // 10))

    digit = smallest(num)

    def build(value):
        if value == 0:
            return 0
        rest = build(value // 10)
        if value % 10 == digit:
            return rest
        return rest * 10 + value % 10

    return build(num)
```

</div>

---

## שאלה 2: מחרוזות וסיווג מילים

### דרך הפתרון

קוראים רצפים של אותיות באנגלית ומונים בכל מילה את התנועות.

מילה מתאימה כאשר מספר התנועות כפול שתיים שווה לאורכה.

שומרים את המילים בצורתן המקורית.

### קוד הפתרון

<div dir="ltr">

```python
def balanced_words(text):
    result = []
    word = ""
    total = 0
    for char in text + " ":
        if "a" <= char <= "z" or "A" <= char <= "Z":
            word += char
        elif word:
            vowels = sum(c.lower() in "aeiou" for c in word)
            if vowels * 2 == len(word):
                result.append(word)
                total += len(word)
            word = ""
    return result, total
```

</div>

---

## שאלה 3: רשימות והיפוך מקטעים

### דרך הפתרון

הופכים מקטע באמצעות החלפת התאים משני הקצוות והתקדמות פנימה.

סורקים את הרשימה לפי מקטעים מרביים ללא אפסים ומזמנים את סעיף א פעם אחת לכל מקטע מתאים.

### קוד הפתרון

<div dir="ltr">

```python
def reverse_list_section(numbers, start, end):
    while start < end:
        numbers[start], numbers[end] = numbers[end], numbers[start]
        start += 1
        end -= 1


def reverse_nonzero_segments(numbers):
    count = 0
    i = 0
    while i < len(numbers):
        if numbers[i] == 0:
            i += 1
        else:
            start = i
            while i < len(numbers) and numbers[i] != 0:
                i += 1
            if i - start >= 2:
                reverse_list_section(numbers, start, i - 1)
                count += 1
    return count
```

</div>

---

## שאלה 4: מבני נתונים וחישוב שעות עבודה

### דרך הפתרון

סוכמים תחילה את כל הדיווחים של העובד ביום המבוקש.

משלמים בתעריף רגיל על שמונה השעות הראשונות ובתעריף מוגדל על היתרה.

בדוח בודקים כל יום מדווח פעם אחת בלבד עבור כל עובד.

### קוד הפתרון

<div dir="ltr">

```python
def daily_work_pay(employees, work, employee_id, day):
    employee = next((e for e in employees if e["id"] == employee_id), None)
    if employee is None:
        return -1, -1
    hours = sum(w["hours"] for w in work
                if w["employee_id"] == employee_id and w["day"] == day)
    overtime = max(0, hours - 8)
    pay = (min(hours, 8) + 1.5 * overtime) * employee["rate"]
    return overtime, pay


def payroll_period_report(employees, work, start_day, end_day):
    result = {}
    for employee in employees:
        i = employee["id"]
        days = {w["day"] for w in work
                if w["employee_id"] == i and start_day <= w["day"] <= end_day}
        overtime = 0
        pay = 0
        for day in days:
            extra, amount = daily_work_pay(employees, work, i, day)
            overtime += extra
            pay += amount
        result[i] = (overtime, pay)
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (remove_smallest_digits(35225)) == (355), "remove_smallest_digits example 1"
    assert (remove_smallest_digits(10902)) == (192), "remove_smallest_digits example 2"
    assert (remove_smallest_digits(2121)) == (22), "remove_smallest_digits example 3"
    assert (remove_smallest_digits(8797)) == (89), "remove_smallest_digits example 4"
    assert (remove_smallest_digits(4444)) == (0), "remove_smallest_digits example 5"
    assert (remove_smallest_digits(7)) == (0), "remove_smallest_digits example 6"
    assert (remove_smallest_digits(0)) == (0), "remove_smallest_digits example 7"
    assert (balanced_words("Code, DATA! sky book")) == ((["Code", "DATA", "book"], 12)), "balanced_words example 8"
    assert (balanced_words("a1B; to-to")) == ((["to", "to"], 4)), "balanced_words example 9"
    assert (balanced_words("AI cat dog")) == (([], 0)), "balanced_words example 10"
    assert (balanced_words("ab ECHO")) == ((["ab", "ECHO"], 6)), "balanced_words example 11"
    assert (balanced_words("")) == (([], 0)), "balanced_words example 12"
    numbers = [3, 5, 1, 0, 8, 2, 0, 0, 7, 9]
    values = [4, 7, 2, 9, 1]
    assert (reverse_list_section(values, 1, 3)) == (None), "reverse_list_section example 13"
    assert (values) == ([4, 9, 2, 7, 1]), "reverse_list_section state example 14"
    assert (reverse_list_section(values, 0, 4)) == (None), "reverse_list_section example 15"
    assert (values) == ([1, 7, 2, 9, 4]), "reverse_list_section state example 16"
    assert (reverse_list_section(values, 2, 2)) == (None), "reverse_list_section example 17"
    assert (values) == ([1, 7, 2, 9, 4]), "reverse_list_section state example 18"
    numbers = [3, 5, 1, 0, 8, 2, 0, 0, 7, 9]
    assert (reverse_nonzero_segments(numbers)) == (3), "reverse_nonzero_segments example 19"
    assert (numbers) == ([1, 5, 3, 0, 2, 8, 0, 0, 9, 7]), "reverse_nonzero_segments state extra example 1"
    numbers = [0, -1, 0, 4, 4, 0, 3]
    assert (reverse_nonzero_segments(numbers)) == (1), "reverse_nonzero_segments example 20"
    assert (numbers) == ([0, -1, 0, 4, 4, 0, 3]), "reverse_nonzero_segments state extra example 2"
    assert (reverse_nonzero_segments([])) == (0), "reverse_nonzero_segments example 21"
    assert (reverse_nonzero_segments([0, 0])) == (0), "reverse_nonzero_segments example 22"
    assert (reverse_nonzero_segments([7])) == (0), "reverse_nonzero_segments example 23"
    employees = [ {"id": 1, "name": "Dana", "rate": 80}, {"id": 2, "name": "Avi", "rate": 60}, {"id": 3, "name": "Noa", "rate": 100} ]
    work = [ {"employee_id": 1, "day": 1, "hours": 5}, {"employee_id": 1, "day": 1, "hours": 5}, {"employee_id": 1, "day": 2, "hours": 6}, {"employee_id": 2, "day": 1, "hours": 8}, {"employee_id": 2, "day": 2, "hours": 9}, {"employee_id": 2, "day": 4, "hours": 3} ]
    assert (daily_work_pay(employees, work, 1, 1)) == ((2, 880.0)), "daily_work_pay example 24"
    assert (daily_work_pay(employees, work, 1, 2)) == ((0, 480.0)), "daily_work_pay example 25"
    assert (daily_work_pay(employees, work, 2, 1)) == ((0, 480.0)), "daily_work_pay example 26"
    assert (daily_work_pay(employees, work, 2, 2)) == ((1, 570.0)), "daily_work_pay example 27"
    assert (daily_work_pay(employees, work, 3, 1)) == ((0, 0)), "daily_work_pay example 28"
    assert (daily_work_pay(employees, work, 9, 1)) == ((-1, -1)), "daily_work_pay example 29"
    assert (payroll_period_report(employees, work, 1, 2)) == ({1: (2, 1360.0), 2: (1, 1050.0), 3: (0, 0)}), "payroll_period_report example 30"
    assert (payroll_period_report(employees, work, 2, 4)) == ({1: (0, 480.0), 2: (1, 750.0), 3: (0, 0)}), "payroll_period_report example 31"
    assert (payroll_period_report(employees, work, 3, 3)) == ({1: (0, 0), 2: (0, 0), 3: (0, 0)}), "payroll_period_report example 32"
    assert (payroll_period_report(employees, [], 1, 5)) == ({1: (0, 0), 2: (0, 0), 3: (0, 0)}), "payroll_period_report example 33"
    assert (payroll_period_report([], [], 1, 5)) == ({}), "payroll_period_report example 34"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_043.md) | [כל המבחנים](README.md)

</div>
