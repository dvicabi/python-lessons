<div dir="rtl">

# פתרון מבחן דוגמה 045

[חזרה למבחן](exam_045.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

שומרים ברקורסיה את האינדקס של הערך המינימלי שנמצא.

כאשר הערך החדש קטן או שווה לערך המינימלי מעדכנים את האינדקס, כך שהמופע האחרון נשמר.

### קוד הפתרון

<div dir="ltr">

```python
def last_minimum_index(numbers):
    def scan(i, best):
        if i == len(numbers):
            return best
        if best == -1 or numbers[i] <= numbers[best]:
            best = i
        return scan(i + 1, best)
    return scan(0, -1)
```

</div>

---

## שאלה 2: מחרוזות ופענוח משך זמן

### דרך הפתרון

מפרקים את המחרוזת למקטעים.

בודקים את הספרות ואת היחידה בכל מקטע ומכפילים במקדם ההמרה לשניות.

כל מקטע לא תקין גורם להחזרת מינוס 1.

### קוד הפתרון

<div dir="ltr">

```python
def duration_in_seconds(text):
    multipliers = {"h": 3600, "m": 60, "s": 1}
    total = 0
    for part in text.split():
        if len(part) < 2 or part[-1] not in multipliers:
            return -1
        digits = part[:-1]
        if any(c not in "0123456789" for c in digits):
            return -1
        total += int(digits) * multipliers[part[-1]]
    return total
```

</div>

---

## שאלה 3: מטריצות ומיון עמודות

### דרך הפתרון

מממשים מיון בחירה לכל עמודה בנפרד.

מאתרים את אינדקס המינימום מהשורה הנוכחית ומחליפים רק אם הוא שונה מהאינדקס הנוכחי.

לא יוצרים עמודות חדשות.

### קוד הפתרון

<div dir="ltr">

```python
def minimum_column_row(matrix, col, start_row):
    best = start_row
    for r in range(start_row + 1, len(matrix)):
        if matrix[r][col] < matrix[best][col]:
            best = r
    return best


def sort_matrix_columns(matrix):
    if not matrix:
        return 0
    swaps = 0
    for c in range(len(matrix[0])):
        for r in range(len(matrix)):
            best = minimum_column_row(matrix, c, r)
            if best != r:
                matrix[r][c], matrix[best][c] = matrix[best][c], matrix[r][c]
                swaps += 1
    return swaps
```

</div>

---

## שאלה 4: מבני נתונים וניהול שטח אחסון

### דרך הפתרון

מחשבים את השטח הפנוי של תיקיית היעד ומאחדים מזהי קבצים כפולים.

בודקים את תקינות כל המזהים ואת סך הגודל הנוסף לפני ביצוע שינוי כלשהו.

רק לאחר הצלחת כל הבדיקות מעדכנים את מיקומי הקבצים.

### קוד הפתרון

<div dir="ltr">

```python
def folder_free_space(folders, files, folder_id):
    folder = next((f for f in folders if f["id"] == folder_id), None)
    if folder is None:
        return -1
    return folder["quota"] - sum(f["size"] for f in files if f["folder_id"] == folder_id)


def move_files_together(folders, files, file_ids, destination_id):
    free = folder_free_space(folders, files, destination_id)
    if free < 0:
        return False
    catalog = {f["id"]: f for f in files}
    ids = set(file_ids)
    if any(i not in catalog for i in ids):
        return False
    needed = sum(catalog[i]["size"] for i in ids
                 if catalog[i]["folder_id"] != destination_id)
    if needed > free:
        return False
    for i in ids:
        catalog[i]["folder_id"] = destination_id
    return True
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (last_minimum_index([4, 1, 7, 1, 5])) == (3), "last_minimum_index example 1"
    assert (last_minimum_index([-2, -5, -5])) == (2), "last_minimum_index example 2"
    assert (last_minimum_index([9, 9, 9])) == (2), "last_minimum_index example 3"
    assert (last_minimum_index([1, 2, 3])) == (0), "last_minimum_index example 4"
    assert (last_minimum_index([7])) == (0), "last_minimum_index example 5"
    assert (last_minimum_index([])) == (-1), "last_minimum_index example 6"
    h = "hours"
    m = "minutes"
    s = "seconds"
    assert (duration_in_seconds("1h 20m 30s")) == (4830), "duration_in_seconds example 7"
    assert (duration_in_seconds("30s 2m 30s")) == (180), "duration_in_seconds example 8"
    assert (duration_in_seconds("  90m  ")) == (5400), "duration_in_seconds example 9"
    assert (duration_in_seconds("0h 0s")) == (0), "duration_in_seconds example 10"
    assert (duration_in_seconds("1H")) == (-1), "duration_in_seconds example 11"
    assert (duration_in_seconds("2.5h")) == (-1), "duration_in_seconds example 12"
    assert (duration_in_seconds("10m -2s")) == (-1), "duration_in_seconds example 13"
    assert (duration_in_seconds("h")) == (-1), "duration_in_seconds example 14"
    assert (duration_in_seconds("")) == (0), "duration_in_seconds example 15"
    matrix = [[5, 2, 8], [1, 9, 3], [4, 0, 3]]
    assert (minimum_column_row(matrix, 0, 0)) == (1), "minimum_column_row example 16"
    assert (minimum_column_row(matrix, 0, 2)) == (2), "minimum_column_row example 17"
    assert (minimum_column_row(matrix, 1, 0)) == (2), "minimum_column_row example 18"
    assert (minimum_column_row(matrix, 2, 0)) == (1), "minimum_column_row example 19"
    matrix = [[5, 2, 8], [1, 9, 3], [4, 0, 3]]
    assert (sort_matrix_columns(matrix)) == (6), "sort_matrix_columns example 20"
    assert (matrix) == ([[1, 0, 3], [4, 2, 3], [5, 9, 8]]), "sort_matrix_columns state example 21"
    assert (sort_matrix_columns(matrix)) == (0), "sort_matrix_columns example 22"
    assert (sort_matrix_columns([[4], [1], [3]])) == (2), "sort_matrix_columns example 23"
    assert (sort_matrix_columns([[1, 2, 3]])) == (0), "sort_matrix_columns example 24"
    assert (sort_matrix_columns([[], []])) == (0), "sort_matrix_columns example 25"
    assert (sort_matrix_columns([])) == (0), "sort_matrix_columns example 26"
    folders = [ {"id": 1, "name": "Work", "quota": 100}, {"id": 2, "name": "Media", "quota": 60}, {"id": 3, "name": "Archive", "quota": 80} ]
    files = [ {"id": 101, "name": "notes", "size": 25, "folder_id": 1}, {"id": 102, "name": "video", "size": 40, "folder_id": 2}, {"id": 103, "name": "report", "size": 55, "folder_id": 1}, {"id": 104, "name": "photo", "size": 10, "folder_id": 2} ]
    assert (folder_free_space(folders, files, 1)) == (20), "folder_free_space example 27"
    assert (folder_free_space(folders, files, 2)) == (10), "folder_free_space example 28"
    assert (folder_free_space(folders, files, 3)) == (80), "folder_free_space example 29"
    assert (folder_free_space(folders, files, 9)) == (-1), "folder_free_space example 30"
    assert (move_files_together(folders, files, [101, 102], 2)) == (False), "move_files_together example 31"
    assert ([f["folder_id"] for f in files]) == ([1, 2, 1, 2]), "move_files_together state example 32"
    assert (move_files_together(folders, files, [101, 101, 103], 3)) == (True), "move_files_together example 33"
    assert ([f["folder_id"] for f in files]) == ([3, 2, 3, 2]), "move_files_together state example 34"
    assert (move_files_together(folders, files, [103], 3)) == (True), "move_files_together example 35"
    assert ([f["folder_id"] for f in files]) == ([3, 2, 3, 2]), "move_files_together state example 36"
    assert (move_files_together(folders, files, [104, 999], 1)) == (False), "move_files_together example 37"
    assert ([f["folder_id"] for f in files]) == ([3, 2, 3, 2]), "move_files_together state example 38"
    assert (folder_free_space(folders, files, 3)) == (0), "folder_free_space example 39"
    assert (folder_free_space(folders, files, 1)) == (100), "folder_free_space example 40"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_045.md) | [כל המבחנים](README.md)

</div>
