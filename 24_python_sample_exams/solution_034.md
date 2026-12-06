<div dir="rtl">

# פתרון מבחן דוגמה 034

[חזרה למבחן](exam_034.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

ברשימה ממוינת ערך מופיע פעם אחת רק אם שני שכניו, כאשר הם קיימים, שונים ממנו.

בודקים כל אינדקס ברקורסיה ומוסיפים את הערכים העומדים בשני התנאים.

### קוד הפתרון

<div dir="ltr">

```python
def count_singleton_groups(numbers):
    def scan(i):
        if i == len(numbers):
            return 0
        left_ok = i == 0 or numbers[i - 1] != numbers[i]
        right_ok = i == len(numbers) - 1 or numbers[i + 1] != numbers[i]
        return int(left_ok and right_ok) + scan(i + 1)

    return scan(0)
```

</div>

---

## שאלה 2: מחרוזות ואימות מספר סידורי

### דרך הפתרון

מנקים רווחים בקצוות, מפצלים לשלושה חלקים ובודקים את אורכם ואת סוגי התווים.

ספרת הביקורת מתקבלת משארית סכום הספרות ב־10.

שומרים את החלק המספרי כמחרוזת כדי שלא לאבד אפסים מובילים.

### קוד הפתרון

<div dir="ltr">

```python
def normalize_serial_number(serial):
    parts = serial.strip().split("-")
    if len(parts) != 3:
        return ""
    prefix, number, check = parts
    if len(prefix) != 3 or not prefix.isalpha():
        return ""
    if len(number) != 4 or not number.isdigit():
        return ""
    if len(check) != 1 or not check.isdigit():
        return ""
    if sum(int(digit) for digit in number) % 10 != int(check):
        return ""
    return prefix.upper() + "-" + number + "-" + check
```

</div>

---

## שאלה 3: מטריצות ומסלולים של חיישן נייד

### דרך הפתרון

ממפים כל כיוון לשינוי בשורה ובעמודה ומחשבים את התא הבא.

אם התא חסום או נמצא מחוץ למטריצה נשארים במקום.

במסלול שומרים רק צעדים מוצלחים ברשימת המיקומים וסופרים ביקורים ייחודיים באמצעות קבוצה.

### קוד הפתרון

<div dir="ltr">

```python
def next_grid_position(grid, row, col, direction):
    steps = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    dr, dc = steps[direction]
    r, c = row + dr, col + dc
    if 0 <= r < len(grid) and 0 <= c < len(grid[r]) and grid[r][c] == 0:
        return r, c
    return row, col


def trace_grid_route(grid, row, col, directions):
    path = [(row, col)]
    failures = 0
    for direction in directions:
        r, c = next_grid_position(grid, row, col, direction)
        if (r, c) == (row, col):
            failures += 1
        else:
            row, col = r, c
            path.append((row, col))
    return path, failures, len(set(path))
```

</div>

---

## שאלה 4: מבני נתונים וניהול תקלות ציוד

### דרך הפתרון

שומרים לכל תקלה את הדיווח בעל הזמן הגבוה ביותר, ללא תלות בסדר הכרונולוגי של המאגר.

סדר הכנסת המפתחות נשמר כך שאפשר להחזיר את התקלות הפתוחות לפי סדר הופעתן הראשון.

מרכזים את מספר התקלות ושמות המכונות לפי מחלקות.

### קוד הפתרון

<div dir="ltr">

```python
def open_fault_ids(machines, reports, machine_id):
    if not any(m["id"] == machine_id for m in machines):
        return []
    latest = {}
    for report in reports:
        if report["machine_id"] == machine_id:
            i = report["fault_id"]
            if i not in latest or report["time"] > latest[i]["time"]:
                latest[i] = report
    return [i for i in latest if latest[i]["status"] == "open"]


def department_fault_report(machines, reports):
    result = {}
    for machine in machines:
        department = machine["department"]
        count, names = result.get(department, (0, []))
        faults = open_fault_ids(machines, reports, machine["id"])
        if faults:
            names.append(machine["name"])
        result[department] = (count + len(faults), names)
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (count_singleton_groups([1, 1, 2, 3, 3, 4])) == (2), "count_singleton_groups example 1"
    assert (count_singleton_groups([-3, -2, 0, 0, 7])) == (3), "count_singleton_groups example 2"
    assert (count_singleton_groups([2, 2, 2])) == (0), "count_singleton_groups example 3"
    assert (count_singleton_groups([1, 2, 3])) == (3), "count_singleton_groups example 4"
    assert (count_singleton_groups([9])) == (1), "count_singleton_groups example 5"
    assert (count_singleton_groups([])) == (0), "count_singleton_groups example 6"
    assert (normalize_serial_number("abc-1234-0")) == ("ABC-1234-0"), "normalize_serial_number example 7"
    assert (normalize_serial_number("  xYz-0095-4  ")) == ("XYZ-0095-4"), "normalize_serial_number example 8"
    assert (normalize_serial_number("ABC-1234-9")) == (""), "normalize_serial_number example 9"
    assert (normalize_serial_number("A1C-1234-0")) == (""), "normalize_serial_number example 10"
    assert (normalize_serial_number("ABCD-1234-0")) == (""), "normalize_serial_number example 11"
    assert (normalize_serial_number("ABC-12 4-7")) == (""), "normalize_serial_number example 12"
    assert (normalize_serial_number("abc-0000-0")) == ("ABC-0000-0"), "normalize_serial_number example 13"
    assert (normalize_serial_number("")) == (""), "normalize_serial_number example 14"
    grid = [ [0, 0, 1, 0], [0, 0, 0, 0], [1, 0, 1, 0] ]
    assert (next_grid_position(grid, 0, 0, "R")) == ((0, 1)), "next_grid_position example 15"
    assert (next_grid_position(grid, 0, 1, "R")) == ((0, 1)), "next_grid_position example 16"
    assert (next_grid_position(grid, 0, 0, "U")) == ((0, 0)), "next_grid_position example 17"
    assert (next_grid_position(grid, 1, 2, "R")) == ((1, 3)), "next_grid_position example 18"
    assert (next_grid_position(grid, 1, 2, "D")) == ((1, 2)), "next_grid_position example 19"
    assert (trace_grid_route(grid, 0, 0, "RRDRRDL")) == (( [(0, 0), (0, 1), (1, 1), (1, 2), (1, 3), (2, 3)], 2, 6 )), "trace_grid_route example 20"
    assert (trace_grid_route(grid, 0, 0, "RLRL")) == (([(0, 0), (0, 1), (0, 0), (0, 1), (0, 0)], 0, 2)), "trace_grid_route example 21"
    assert (trace_grid_route(grid, 0, 0, "")) == (([(0, 0)], 0, 1)), "trace_grid_route example 22"
    machines = [ {"id": 1, "name": "Press", "department": 10}, {"id": 2, "name": "Cutter", "department": 10}, {"id": 3, "name": "Robot", "department": 20}, {"id": 4, "name": "Pump", "department": 30} ]
    reports = [ {"machine_id": 1, "fault_id": 101, "time": 3, "status": "closed"}, {"machine_id": 1, "fault_id": 101, "time": 1, "status": "open"}, {"machine_id": 1, "fault_id": 102, "time": 2, "status": "open"}, {"machine_id": 2, "fault_id": 101, "time": 4, "status": "open"}, {"machine_id": 3, "fault_id": 201, "time": 5, "status": "closed"}, {"machine_id": 3, "fault_id": 201, "time": 6, "status": "open"} ]
    assert (open_fault_ids(machines, reports, 1)) == ([102]), "open_fault_ids example 23"
    assert (open_fault_ids(machines, reports, 2)) == ([101]), "open_fault_ids example 24"
    assert (open_fault_ids(machines, reports, 3)) == ([201]), "open_fault_ids example 25"
    assert (open_fault_ids(machines, reports, 4)) == ([]), "open_fault_ids example 26"
    assert (open_fault_ids(machines, reports, 9)) == ([]), "open_fault_ids example 27"
    assert (department_fault_report(machines, reports)) == ({ 10: (2, ["Press", "Cutter"]), 20: (1, ["Robot"]), 30: (0, []) }), "department_fault_report example 28"
    assert (department_fault_report(machines, [])) == ({10: (0, []), 20: (0, []), 30: (0, [])}), "department_fault_report example 29"
    assert (department_fault_report([], [])) == ({}), "department_fault_report example 30"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_034.md) | [כל המבחנים](README.md)

</div>
