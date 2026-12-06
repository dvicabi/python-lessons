<div dir="rtl">

# פתרון מבחן דוגמה 058

[חזרה למבחן](exam_058.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וחיפוש גבולות ברשימה

### דרך הפתרון

מבצעים שני חיפושים בינאריים רקורסיביים בתחום חצי פתוח.

בחיפוש הראשון מאתרים את האינדקס הראשון שאינו קטן מהיעד, ובחיפוש השני את הראשון שגדול ממנו.

שני האינדקסים הם מספר האיברים העומדים בכל אחד מהתנאים.

### קוד הפתרון

<div dir="ltr">

```python
def sorted_value_bounds(numbers, target):
    def search(low, high, upper):
        if low == high:
            return low
        mid = (low + high) // 2
        if numbers[mid] < target or (upper and numbers[mid] == target):
            return search(mid + 1, high, upper)
        return search(low, mid, upper)
    return search(0, len(numbers), False), search(0, len(numbers), True)
```

</div>

---

## שאלה 2: מחרוזות ופענוח קוד מקוצר

### דרך הפתרון

סורקים את הקלט באמצעות אינדקס.

תו רגיל מועתק כמות שהוא, והוראת חזרה תקינה צורכת שלושה תווים בדיוק.

שגיאה בכל הוראה מבטלת את התוצאה כולה.

### קוד הפתרון

<div dir="ltr">

```python
def decode_repeat_commands(text):
    result = []
    i = 0
    while i < len(text):
        if text[i] != "~":
            result.append(text[i])
            i += 1
        else:
            if i + 2 >= len(text) or text[i + 1] not in "123456789":
                return None
            result.append(text[i + 2] * int(text[i + 1]))
            i += 3
    return "".join(result)
```

</div>

---

## שאלה 3: מטריצות וחישוב יחסי לחציון

### דרך הפתרון

ממיינים עותק של השורה ומחשבים את הערך האמצעי או ממוצע שני האמצעיים.

בסעיף ב מחשבים את החציון פעם אחת לכל שורה, ואז מסווגים כל תא ביחס אליו.

### קוד הפתרון

<div dir="ltr">

```python
def row_median(matrix, row):
    values = sorted(matrix[row])
    mid = len(values) // 2
    if len(values) % 2:
        return values[mid]
    return (values[mid - 1] + values[mid]) / 2


def median_relative_matrix(matrix):
    if not matrix or not matrix[0]:
        return []
    result = []
    for r in range(len(matrix)):
        median = row_median(matrix, r)
        result.append([1 if value > median else -1 if value < median else 0
                       for value in matrix[r]])
    return result
```

</div>

---

## שאלה 4: מבני נתונים ושיבוץ עבודות לפי קיבולת

### דרך הפתרון

מסננים עובדים לפי מיומנות וקיבולת מספקת.

מבין המתאימים בוחרים את הקיבולת הנותרת הקטנה ביותר אחרי העבודה.

בסימולציה מעדכנים את הקיבולת רק בעקבות שיבוץ מוצלח.

### קוד הפתרון

<div dir="ltr">

```python
def choose_worker_for_job(workers, job):
    best = None
    for worker in workers:
        if job["skill"] in worker["skills"] and worker["capacity"] >= job["hours"]:
            if best is None or worker["capacity"] < best["capacity"]:
                best = worker
    return -1 if best is None else best["id"]


def assign_jobs_by_capacity(workers, jobs):
    catalog = {worker["id"]: worker for worker in workers}
    assigned = []
    rejected = []
    for job in jobs:
        worker_id = choose_worker_for_job(workers, job)
        if worker_id == -1:
            rejected.append(job["id"])
        else:
            catalog[worker_id]["capacity"] -= job["hours"]
            assigned.append((job["id"], worker_id))
    return assigned, rejected
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (sorted_value_bounds([1, 2, 2, 2, 5], 2)) == ((1, 4))
    assert (sorted_value_bounds([1, 2, 2, 2, 5], 3)) == ((4, 4))
    assert (sorted_value_bounds([1, 2, 2, 2, 5], 0)) == ((0, 0))
    assert (sorted_value_bounds([1, 2, 2, 2, 5], 9)) == ((5, 5))
    assert (sorted_value_bounds([4, 4, 4], 4)) == ((0, 3))
    assert (sorted_value_bounds([], 7)) == ((0, 0))
    assert (decode_repeat_commands("A~3bC")) == ("AbbbC")
    assert (decode_repeat_commands("~2~~3x")) == ("~~xxx")
    assert (decode_repeat_commands("~42")) == ("2222")
    assert (decode_repeat_commands("hello")) == ("hello")
    assert (decode_repeat_commands("~0a")) == (None)
    assert (decode_repeat_commands("end~")) == (None)
    assert (decode_repeat_commands("~3")) == (None)
    assert (decode_repeat_commands("")) == ("")
    matrix = [[4, 2, 7, 1], [3, 5, 2, 6], [8, 1, 4, 3]]
    assert (row_median(matrix, 0)) == (3)
    assert (row_median(matrix, 1)) == (4)
    assert (row_median(matrix, 2)) == (3.5)
    assert (row_median([[9, 1, 3]], 0)) == (3)
    assert (row_median([[4]], 0)) == (4)
    assert (median_relative_matrix([[4, 2, 7, 1], [3, 5, 2, 6], [8, 1, 4, 3]])) == ([[1, -1, 1, -1], [-1, 1, -1, 1], [1, -1, 1, -1]])
    assert (median_relative_matrix([[2, 2, 2], [7, 1, 5]])) == ([[0, 0, 0], [1, -1, 0]])
    assert (median_relative_matrix([[1, 9]])) == ([[-1, 1]])
    assert (median_relative_matrix([[4]])) == ([[0]])
    assert (median_relative_matrix([[], []])) == ([])
    assert (median_relative_matrix([])) == ([])
    workers = [ {"id": 1, "name": "Dana", "skills": ["Python", "SQL"], "capacity": 5}, {"id": 2, "name": "Avi", "skills": ["Python"], "capacity": 8}, {"id": 3, "name": "Noa", "skills": ["SQL", "Web"], "capacity": 4} ]
    jobs = [ {"id": 101, "skill": "Python", "hours": 4}, {"id": 102, "skill": "SQL", "hours": 3}, {"id": 103, "skill": "Python", "hours": 5}, {"id": 104, "skill": "Web", "hours": 2}, {"id": 105, "skill": "Python", "hours": 2}, {"id": 106, "skill": "Java", "hours": 1}, {"id": 107, "skill": "SQL", "hours": 1} ]
    assert (choose_worker_for_job(workers, jobs[0])) == (1)
    assert (choose_worker_for_job(workers, jobs[1])) == (3)
    assert (choose_worker_for_job(workers, jobs[2])) == (1)
    assert (choose_worker_for_job(workers, jobs[3])) == (3)
    assert (choose_worker_for_job(workers, jobs[4])) == (1)
    assert (choose_worker_for_job(workers, jobs[5])) == (-1)
    assert (choose_worker_for_job(workers, jobs[6])) == (3)
    assert (assign_jobs_by_capacity(workers, jobs)) == (([(101, 1), (102, 3), (103, 2), (105, 2), (107, 1)], [104, 106]))
    assert ([w["capacity"] for w in workers]) == ([0, 1, 1])
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_058.md) | [כל המבחנים](README.md)

</div>
