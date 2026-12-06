<div dir="rtl">

# פתרון מבחן דוגמה 018

[חזרה למבחן](exam_018.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

סורקים את הרשימה מימין לשמאל ברקורסיה.

שומרים את סכום האיברים שאחרי האיבר הנוכחי, ומוסיפים לספירה רק אם ערכו גדול ממש מהסכום.

### קוד הפתרון

<div dir="ltr">

```python
def count_dominant_elements(numbers):
    def scan(i, suffix_sum):
        if i < 0:
            return 0
        value = numbers[i]
        return int(value > suffix_sum) + scan(i - 1, suffix_sum + value)
    return scan(len(numbers) - 1, 0)
```

</div>

---

## שאלה 2: מחרוזות והשלמת תבניות

### דרך הפתרון

סורקים את התבנית משמאל לימין.

כאשר מגיעים לשדה, מאתרים את הסוגר הסוגר ומעתיקים את הערך מהמילון אם קיים.

הערך המוכנס אינו נסרק מחדש.

### קוד הפתרון

<div dir="ltr">

```python
def fill_template(template, values):
    result = []
    i = 0
    while i < len(template):
        if template[i] == "{":
            end = template.index("}", i + 1)
            name = template[i + 1:end]
            result.append(values.get(name, template[i:end + 1]))
            i = end + 1
        else:
            result.append(template[i])
            i += 1
    return "".join(result)
```

</div>

---

## שאלה 3: רשימות ובחירת זוג ערכים

### דרך הפתרון

בודקים את המרחק מהיעד עבור כל בן זוג אפשרי ומעדכנים רק כאשר נמצא מרחק קטן יותר.

בסעיף השני עוברים על הרשימה הראשונה ומפעילים את פונקציית העזר עבור כל איבר, תוך שמירת סדר השוויון.

### קוד הפתרון

<div dir="ltr">

```python
def closest_partner(value, numbers, target):
    best = -1
    best_distance = None
    for i in range(len(numbers)):
        distance = abs(value + numbers[i] - target)
        if best_distance is None or distance < best_distance:
            best = i
            best_distance = distance
    return best


def closest_pair(first, second, target):
    if not first or not second:
        return -1, -1, -1
    best = (-1, -1, -1)
    for i in range(len(first)):
        j = closest_partner(first[i], second, target)
        distance = abs(first[i] + second[j] - target)
        if best[0] == -1 or distance < best[2]:
            best = (i, j, distance)
    return best
```

</div>

---

## שאלה 4: מבני נתונים וחישוב עלויות פרויקטים

### דרך הפתרון

מאתרים את העובד ומסכמים את כל דיווחי השעות שלו בפרויקט, כולל דיווחים חוזרים.

את הדוח המחלקתי בונים באמצעות סעיף א ומעדכנים לכל מחלקה את הסכום ואת רשימת העובדים.

### קוד הפתרון

<div dir="ltr">

```python
def employee_project_cost(employees, reports, employee_id, project):
    employee = next((e for e in employees if e["id"] == employee_id), None)
    if employee is None:
        return -1, -1
    hours = sum(r["hours"] for r in reports
                if r["employee_id"] == employee_id and r["project"] == project)
    return hours, hours * employee["rate"]


def department_project_report(employees, reports, project):
    result = {}
    for employee in employees:
        department = employee["department"]
        hours, cost, names = result.get(department, (0, 0, []))
        h, c = employee_project_cost(employees, reports, employee["id"], project)
        if h > 0:
            names.append(employee["name"])
        result[department] = (hours + h, cost + c, names)
    return result
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert count_dominant_elements([7, 2, 3, 1]) == 3
    assert count_dominant_elements([1, 1, 1]) == 1
    assert count_dominant_elements([-1, -3, -2]) == 1
    assert count_dominant_elements([0, 0]) == 0
    assert count_dominant_elements([]) == 0
    values = {"name": "Dana", "course": "Python", "score": "95"}
    assert fill_template("Hello {name}, your {course} score is {score}.", values) == "Hello Dana, your Python score is 95."
    assert fill_template("{name}/{name}/{unknown}", values) == "Dana/Dana/{unknown}"
    assert fill_template("{A}{B}", {"A": "{B}", "B": "X"}) == "{B}X"
    assert fill_template("X{empty}Y", {"empty": ""}) == "XY"
    assert fill_template("", values) == ""
    first = [4, 10, 1]
    second = [7, 3, 8]
    assert closest_partner(4, second, 12) == 2
    assert closest_partner(10, second, 12) == 1
    assert closest_partner(5, [3, 7], 10) == 0
    assert closest_partner(4, [], 12) == -1
    assert closest_pair(first, second, 12) == (0, 2, 0)
    assert closest_pair([4, 6], [6, 4], 10) == (0, 0, 0)
    assert closest_pair([-4, 1], [-2, 7], 2) == (0, 1, 1)
    assert closest_pair([], [1, 2], 3) == (-1, -1, -1)
    employees = [{"id": i, "name": n, "department": d, "rate": r} for i, n, d, r in [(1, "Dana", "Dev", 100), (2, "Avi", "Dev", 80), (3, "Noa", "QA", 60), (4, "Eli", "Design", 90)]]
    reports = [{"employee_id": i, "project": p, "hours": h} for i, p, h in [(1, "Alpha", 3), (1, "Alpha", 2), (2, "Alpha", 4), (3, "Alpha", 5), (1, "Beta", 1), (4, "Beta", 2)]]
    assert employee_project_cost(employees, reports, 1, "Alpha") == (5, 500)
    assert employee_project_cost(employees, reports, 3, "Beta") == (0, 0)
    assert employee_project_cost(employees, reports, 9, "Alpha") == (-1, -1)
    assert department_project_report(employees, reports, "Alpha") == {"Dev": (9, 820, ["Dana", "Avi"]), "QA": (5, 300, ["Noa"]), "Design": (0, 0, [])}
    assert department_project_report(employees, reports, "Beta") == {"Dev": (1, 100, ["Dana"]), "QA": (0, 0, []), "Design": (2, 180, ["Eli"])}
    assert department_project_report([], [], "Alpha") == {}
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_018.md) | [כל המבחנים](README.md)

</div>
