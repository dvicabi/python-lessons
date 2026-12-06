<div dir="rtl">

# פתרון מבחן דוגמה 019

[חזרה למבחן](exam_019.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מחלקים את המספר השני לשניים ומחשבים את מכפלת המחצית בקריאה רקורסיבית אחת.

מחברים את התוצאה לעצמה ומוסיפים מופע נוסף של המספר הראשון אם המספר השני אי זוגי.

### קוד הפתרון

<div dir="ltr">

```python
def recursive_multiply(first, second):
    if second == 0:
        return 0
    half = recursive_multiply(first, second // 2)
    result = half + half
    if second % 2 == 1:
        result += first
    return result
```

</div>

---

## שאלה 2: מחרוזות ופיצול שדות

### דרך הפתרון

שומרים מצב המציין אם נמצאים בתוך שדה מוקף בגרשיים.

פסיק מסיים שדה רק מחוץ לגרשיים, ואת השדה האחרון מוסיפים גם אם הוא ריק.

### קוד הפתרון

<div dir="ltr">

```python
def split_quoted_fields(text):
    result = []
    field = []
    in_quotes = False
    for char in text:
        if char == '"':
            in_quotes = not in_quotes
        elif char == "," and not in_quotes:
            result.append("".join(field))
            field = []
        else:
            field.append(char)
    result.append("".join(field))
    return result
```

</div>

---

## שאלה 3: מטריצות וחיפוש תבנית

### דרך הפתרון

בודקים תחילה את כל גבולות התבנית ביחס למיקום הנתון.

אם היא נכנסת במלואה, משווים את התאים המתאימים.

בסעיף השני סורקים את כל המיקומים החוקיים באמצעות פונקציית העזר.

### קוד הפתרון

<div dir="ltr">

```python
def pattern_matches_at(matrix, pattern, row, col):
    if not matrix or row < 0 or col < 0:
        return False
    height = len(pattern)
    width = len(pattern[0])
    if row + height > len(matrix) or col + width > len(matrix[0]):
        return False
    for r in range(height):
        for c in range(width):
            if matrix[row + r][col + c] != pattern[r][c]:
                return False
    return True


def all_pattern_positions(matrix, pattern):
    result = []
    if not matrix:
        return result
    for r in range(len(matrix) - len(pattern) + 1):
        for c in range(len(matrix[0]) - len(pattern[0]) + 1):
            if pattern_matches_at(matrix, pattern, r, c):
                result.append((r, c))
    return result
```

</div>

---

## שאלה 4: מבני נתונים ומיפוי קשרים ברשת

### דרך הפתרון

אוספים מזהי שכנים משני הכיוונים של כל חיבור ומחזירים אותם לפי סדר ההתקנים.

עבור קשר עקיף אוספים את שכני השכנים ומסירים את ההתקן המקורי ואת כל השכנים הישירים.

### קוד הפתרון

<div dir="ltr">

```python
def direct_neighbors(devices, links, device_id):
    if not any(d["id"] == device_id for d in devices):
        return []
    neighbors = set()
    for a, b in links:
        if a == device_id:
            neighbors.add(b)
        if b == device_id:
            neighbors.add(a)
    return [d["id"] for d in devices if d["id"] in neighbors]


def indirect_device_names(devices, links, device_id):
    direct = set(direct_neighbors(devices, links, device_id))
    indirect = set()
    for neighbor in direct:
        indirect.update(direct_neighbors(devices, links, neighbor))
    indirect.difference_update(direct)
    indirect.discard(device_id)
    return [d["name"] for d in devices if d["id"] in indirect]
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert recursive_multiply(7, 6) == 42
    assert recursive_multiply(5, 9) == 45
    assert recursive_multiply(-4, 3) == -12
    assert recursive_multiply(9, 0) == 0
    assert recursive_multiply(0, 100) == 0
    assert split_quoted_fields('a,"b,c",d') == ["a", "b,c", "d"]
    assert split_quoted_fields(',"hello, world",,end,') == ["", "hello, world", "", "end", ""]
    assert split_quoted_fields('"one","two"') == ["one", "two"]
    assert split_quoted_fields('"",x') == ["", "x"]
    assert split_quoted_fields('a, b ,c') == ["a", " b ", "c"]
    assert split_quoted_fields("") == [""]
    matrix = [[1, 2, 1, 2, 0], [3, 4, 3, 4, 8], [1, 2, 1, 2, 0], [3, 4, 3, 4, 9]]
    pattern = [[1, 2], [3, 4]]
    assert pattern_matches_at(matrix, pattern, 0, 0)
    assert pattern_matches_at(matrix, pattern, 2, 2)
    assert not pattern_matches_at(matrix, pattern, 0, 1)
    assert not pattern_matches_at(matrix, pattern, 3, 0)
    assert not pattern_matches_at(matrix, pattern, -1, 0)
    assert not pattern_matches_at([], pattern, 0, 0)
    assert all_pattern_positions(matrix, pattern) == [(0, 0), (0, 2), (2, 0), (2, 2)]
    assert all_pattern_positions([[5, 5, 5]], [[5, 5]]) == [(0, 0), (0, 1)]
    assert all_pattern_positions([[1]], [[1, 2]]) == []
    assert all_pattern_positions(matrix, [[9]]) == [(3, 4)]
    devices = [{"id": i, "name": n} for i, n in enumerate(["Router", "Server", "Printer", "Camera", "Laptop", "Tablet"], 1)]
    links = [(1, 2), (3, 1), (2, 4), (3, 4), (4, 5), (2, 3), (2, 1)]
    assert direct_neighbors(devices, links, 1) == [2, 3]
    assert direct_neighbors(devices, links, 4) == [2, 3, 5]
    assert direct_neighbors(devices, links, 6) == []
    assert indirect_device_names(devices, links, 1) == ["Camera"]
    assert indirect_device_names(devices, links, 2) == ["Laptop"]
    assert indirect_device_names(devices, links, 4) == ["Router"]
    assert indirect_device_names(devices, links, 5) == ["Server", "Printer"]
    assert indirect_device_names(devices, links, 6) == []
    assert indirect_device_names(devices, links, 9) == []
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_019.md) | [כל המבחנים](README.md)

</div>
