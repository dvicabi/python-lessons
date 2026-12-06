<div dir="rtl">

# פתרון מבחן דוגמה 024

[חזרה למבחן](exam_024.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וחיפוש בינארי

### דרך הפתרון

מאתרים באמצעות חיפוש בינארי את המופע הראשון.

כאשר האיבר האמצעי גדול מהיעד או שווה לו, ממשיכים לבדוק שמאלה ורק אז מכריעים אם הוא המופע הראשון.

### קוד הפתרון

<div dir="ltr">

```python
def first_binary_match(numbers, target):
    def search(left, right):
        if left > right:
            return -1
        mid = (left + right) // 2
        if numbers[mid] < target:
            return search(mid + 1, right)
        earlier = search(left, mid - 1)
        if earlier != -1:
            return earlier
        if numbers[mid] == target:
            return mid
        return -1

    return search(0, len(numbers) - 1)
```

</div>

---

## שאלה 2: מחרוזות ופענוח פרמטרים

### דרך הפתרון

מפצלים לפי הסימן המפריד בין הפרמטרים ובכל מקטע מפרידים רק בנקודת השוויון הראשונה.

מנרמלים את המפתח וצוברים את הערכים ברשימה.

### קוד הפתרון

<div dir="ltr">

```python
def parse_parameters(text):
    result = {}
    for part in text.split("&"):
        if "=" in part:
            key, value = part.split("=", 1)
            key = key.strip().lower()
            if key:
                result.setdefault(key, []).append(value.strip())
    return result
```

</div>

---

## שאלה 3: רשימות והשוואה מעגלית

### דרך הפתרון

אינדקס המקור של ערך לאחר הזזה ימינה מתקבל באמצעות חיסור ההזזה ושארית חלוקה באורך הרשימה.

בודקים את כל ההזזות השונות ובשוויון שומרים את הקטנה ביותר.

### קוד הפתרון

<div dir="ltr">

```python
def circular_match_score(first, second, shift):
    n = len(first)
    total = 0
    for i in range(n):
        if first[i] == second[(i - shift) % n]:
            total += 1
    return total


def best_circular_alignment(first, second):
    if not first or len(first) != len(second):
        return -1, 0
    best_shift = 0
    best_score = -1
    for shift in range(len(first)):
        score = circular_match_score(first, second, shift)
        if score > best_score:
            best_shift = shift
            best_score = score
    return best_shift, best_score
```

</div>

---

## שאלה 4: מבני נתונים וניהול משימות

### דרך הפתרון

לכל משימה בוחרים את הדיווח האחרון או את ברירת המחדל.

משימה זמינה רק כאשר היא ממתינה וכל התלויות שלה הושלמו.

שומרים את כל המשימות בעדיפות המרבית לפי סדר המאגר.

### קוד הפתרון

<div dir="ltr">

```python
def current_task_status(tasks, updates, task_id):
    if not any(task["id"] == task_id for task in tasks):
        return None
    status = "pending"
    for update in updates:
        if update["task_id"] == task_id:
            status = update["status"]
    return status


def next_tasks(tasks, updates):
    best = None
    result = []
    for task in tasks:
        if current_task_status(tasks, updates, task["id"]) == "pending":
            if all(current_task_status(tasks, updates, i) == "done"
                   for i in task["requires"]):
                priority = task["priority"]
                if best is None or priority > best:
                    best = priority
                    result = [task["name"]]
                elif priority == best:
                    result.append(task["name"])
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (first_binary_match([1, 2, 2, 2, 5, 8], 2)) == (1), "first_binary_match example 1"
    assert (first_binary_match([3, 3, 3, 3], 3)) == (0), "first_binary_match example 2"
    assert (first_binary_match([1, 4, 7, 9], 9)) == (3), "first_binary_match example 3"
    assert (first_binary_match([1, 4, 7, 9], 5)) == (-1), "first_binary_match example 4"
    assert (first_binary_match([5], 5)) == (0), "first_binary_match example 5"
    assert (first_binary_match([], 5)) == (-1), "first_binary_match example 6"
    assert (parse_parameters("name=Dana&course=Python&course=SQL")) == ({"name": ["Dana"], "course": ["Python", "SQL"]}), "parse_parameters example 7"
    assert (parse_parameters(" A = X &a=Y&empty=&bad&=skip")) == ({"a": ["X", "Y"], "empty": [""]}), "parse_parameters example 8"
    assert (parse_parameters("token=a=b=c&token=a=b=c")) == ({"token": ["a=b=c", "a=b=c"]}), "parse_parameters example 9"
    assert (parse_parameters("x=1&&X=2&x=1")) == ({"x": ["1", "2", "1"]}), "parse_parameters example 10"
    assert (parse_parameters("")) == ({}), "parse_parameters example 11"
    first = [1, 2, 3, 4]
    second = [3, 4, 1, 2]
    assert (circular_match_score(first, second, 0)) == (0), "circular_match_score example 12"
    assert (circular_match_score(first, second, 1)) == (0), "circular_match_score example 13"
    assert (circular_match_score(first, second, 2)) == (4), "circular_match_score example 14"
    assert (circular_match_score(first, second, 6)) == (4), "circular_match_score example 15"
    assert (circular_match_score([1, 1, 2], [1, 2, 1], 0)) == (1), "circular_match_score example 16"
    assert (circular_match_score([1, 1, 2], [1, 2, 1], 1)) == (3), "circular_match_score example 17"
    assert (best_circular_alignment(first, second)) == ((2, 4)), "best_circular_alignment example 18"
    assert (best_circular_alignment([1, 2, 1, 2], [2, 1, 2, 1])) == ((1, 4)), "best_circular_alignment example 19"
    assert (best_circular_alignment([1, 2], [3, 4])) == ((0, 0)), "best_circular_alignment example 20"
    assert (best_circular_alignment([7], [7])) == ((0, 1)), "best_circular_alignment example 21"
    assert (best_circular_alignment([1, 2], [1])) == ((-1, 0)), "best_circular_alignment example 22"
    assert (best_circular_alignment([], [])) == ((-1, 0)), "best_circular_alignment example 23"
    tasks = [ {"id": 1, "name": "Design", "priority": 2, "requires": []}, {"id": 2, "name": "API", "priority": 5, "requires": [1]}, {"id": 3, "name": "Database", "priority": 5, "requires": [1]}, {"id": 4, "name": "Integration", "priority": 9, "requires": [2, 3]}, {"id": 5, "name": "Docs", "priority": 1, "requires": []}, {"id": 6, "name": "Tests", "priority": 8, "requires": [2]} ]
    updates = [ {"task_id": 1, "status": "running"}, {"task_id": 2, "status": "running"}, {"task_id": 1, "status": "done"}, {"task_id": 2, "status": "pending"} ]
    assert (current_task_status(tasks, updates, 1)) == ("done"), "current_task_status example 24"
    assert (current_task_status(tasks, updates, 2)) == ("pending"), "current_task_status example 25"
    assert (current_task_status(tasks, updates, 3)) == ("pending"), "current_task_status example 26"
    assert (current_task_status(tasks, updates, 9)) == (None), "current_task_status example 27"
    assert (next_tasks(tasks, updates)) == (["API", "Database"]), "next_tasks example 28"
    updates2 = updates + [ {"task_id": 2, "status": "done"} ]
    assert (next_tasks(tasks, updates2)) == (["Tests"]), "next_tasks example 29"
    updates3 = updates2 + [ {"task_id": 3, "status": "done"} ]
    assert (next_tasks(tasks, updates3)) == (["Integration"]), "next_tasks example 30"
    assert (next_tasks(tasks, [])) == (["Design"]), "next_tasks example 31"
    assert (next_tasks([], [])) == ([]), "next_tasks example 32"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_024.md) | [כל המבחנים](README.md)

</div>
