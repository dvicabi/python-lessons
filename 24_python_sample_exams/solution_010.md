<div dir="rtl">

# פתרון מבחן דוגמה 010

[חזרה למבחן](exam_010.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בודקים בכל קריאה רקורסיבית את האיבר הנוכחי מול שני שכניו.

שוויון עם אחד השכנים אינו נקודת תפנית.

### קוד הפתרון

<div dir="ltr">

```python
def count_turning_points(numbers):
    def count(i):
        if i >= len(numbers) - 1:
            return 0
        a, b, c = numbers[i - 1], numbers[i], numbers[i + 1]
        return int(a < b > c or a > b < c) + count(i + 1)
    return count(1)
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

מחליפים את המפרידים ברווחים ומפצלים למילים.

המילה הראשונה מומרת לקטנות, וכל מילה נוספת עוברת המרה באמצעות capitalize.

### קוד הפתרון

<div dir="ltr">

```python
def normalize_field_name(text):
    words = text.replace("-", " ").replace("_", " ").split()
    if not words:
        return ""
    return words[0].lower() + "".join(w.capitalize() for w in words[1:])
```

</div>

---

## שאלה 3: מטריצות ועדכון במקום

### דרך הפתרון

מאתרים את השורות והעמודות המכילות אפס במטריצה המקורית לפני העדכון.

רק לאחר סיום האיתור מאפסים את התאים המתאימים, בלי ליצור מטריצה נוספת.

### קוד הפתרון

<div dir="ltr">

```python
def find_zero_rows_and_cols(matrix):
    rows = set()
    cols = set()
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if matrix[r][c] == 0:
                rows.add(r)
                cols.add(c)
    return rows, cols


def zero_affected_lines(matrix):
    rows, cols = find_zero_rows_and_cols(matrix)
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            if r in rows or c in cols:
                matrix[r][c] = 0
```

</div>

---

## שאלה 4: מבני נתונים וניהול השאלות

### דרך הפתרון

לכל השאלה מחשבים את מספר ימי האיחור לפי יום ההחזרה בפועל או היום הנוכחי.

לאחר מכן משווים את סכומי הקנסות של הקוראים לפי סדר הופעתם הראשון.

### קוד הפתרון

<div dir="ltr">

```python
def reader_total_fine(books, loans, reader_name, today):
    rates = {b["id"]: b["daily_fine"] for b in books}
    total = 0
    for loan in loans:
        if loan["reader"] == reader_name:
            end = today if loan["returned"] is None else loan["returned"]
            total += max(0, end - loan["due"]) * rates[loan["book_id"]]
    return total


def readers_with_highest_fine(books, loans, today):
    names = list(dict.fromkeys(loan["reader"] for loan in loans))
    fines = {name: reader_total_fine(books, loans, name, today) for name in names}
    best = max(fines.values(), default=0)
    return [name for name in names if best > 0 and fines[name] == best]
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert count_turning_points([1, 5, 2, 8, 3]) == 3
    assert count_turning_points([2, 2, 1, 3]) == 1
    assert count_turning_points([1, 2, 3, 4]) == 0
    assert count_turning_points([]) == 0
    assert normalize_field_name("  USER__account-ID ") == "userAccountId"
    assert normalize_field_name("device---2ND_value") == "device2ndValue"
    assert normalize_field_name("SINGLE") == "single"
    assert normalize_field_name(" _- ") == ""
    matrix = [[1, 2, 0, 4], [5, 6, 7, 8], [0, 9, 3, 2]]
    assert find_zero_rows_and_cols(matrix) == ({0, 2}, {0, 2})
    assert find_zero_rows_and_cols([]) == (set(), set())
    assert zero_affected_lines(matrix) is None
    assert matrix == [[0, 0, 0, 0], [0, 6, 0, 8], [0, 0, 0, 0]]
    other = [[1, 0], [3, 4]]
    zero_affected_lines(other)
    assert other == [[0, 0], [3, 0]]
    books = [{"id": 101, "daily_fine": 3}, {"id": 102, "daily_fine": 5}, {"id": 103, "daily_fine": 2}]
    loans = [{"book_id": 101, "reader": "Dana", "due": 10, "returned": None}, {"book_id": 102, "reader": "Dana", "due": 12, "returned": 14}, {"book_id": 101, "reader": "Omer", "due": 13, "returned": None}, {"book_id": 103, "reader": "Noa", "due": 20, "returned": None}]
    assert reader_total_fine(books, loans, "Dana", 15) == 25
    assert reader_total_fine(books, loans, "Omer", 15) == 6
    assert reader_total_fine(books, loans, "Noa", 15) == 0
    assert reader_total_fine(books, loans, "Ron", 15) == 0
    assert readers_with_highest_fine(books, loans, 15) == ["Dana"]
    assert readers_with_highest_fine(books, [], 15) == []
    tie = [{"book_id": 101, "reader": "Avi", "due": 10, "returned": 12}, {"book_id": 103, "reader": "Eli", "due": 10, "returned": 13}]
    assert readers_with_highest_fine(books, tie, 15) == ["Avi", "Eli"]
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_010.md) | [כל המבחנים](README.md)

</div>
