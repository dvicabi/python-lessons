<div dir="rtl">

# פתרון מבחן דוגמה 020

[חזרה למבחן](exam_020.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

שומרים שני אינדקסים.

כאשר נמצא ערך מתאים מקדמים את שני האינדקסים, ואחרת מקדמים רק את אינדקס הרשימה שבה מחפשים.

תנאי העצירה מבחינים בין השלמת תת הסדרה לבין סיום רשימת החיפוש.

### קוד הפתרון

<div dir="ltr">

```python
def is_subsequence(sequence, numbers):
    def scan(i, j):
        if i == len(sequence):
            return True
        if j == len(numbers):
            return False
        if sequence[i] == numbers[j]:
            return scan(i + 1, j + 1)
        return scan(i, j + 1)
    return scan(0, 0)
```

</div>

---

## שאלה 2: מחרוזות וחילוץ תגיות

### דרך הפתרון

סורקים את הטקסט ומחפשים סולמית שאחריה אות באנגלית.

לאחר מכן קוראים את יתר התווים המותרים בתגית, ומוסיפים אותה באותיות קטנות רק אם טרם התקבלה.

### קוד הפתרון

<div dir="ltr">

```python
def extract_tags(text):
    result = []
    seen = set()
    i = 0
    while i < len(text):
        if text[i] == "#" and i + 1 < len(text) and text[i + 1].isalpha():
            j = i + 1
            while j < len(text) and (text[j].isalnum() or text[j] == "_"):
                j += 1
            tag = text[i + 1:j].lower()
            if tag not in seen:
                seen.add(tag)
                result.append(tag)
            i = j
        else:
            i += 1
    return result
```

</div>

---

## שאלה 3: מטריצות ומסגרות

### דרך הפתרון

מחשבים את סכום המסגרת באמצעות סריקת השורות העליונה והתחתונה, ואז העמודות הצדדיות ללא הפינות.

בסעיף השני בודקים את כל מיקומי הריבוע החוקיים ומעדכנים רק בשיפור ממש.

### קוד הפתרון

<div dir="ltr">

```python
def square_border_sum(matrix, row, col, size):
    if size == 1:
        return matrix[row][col]
    bottom = row + size - 1
    right = col + size - 1
    total = 0
    for c in range(col, right + 1):
        total += matrix[row][c] + matrix[bottom][c]
    for r in range(row + 1, bottom):
        total += matrix[r][col] + matrix[r][right]
    return total


def best_square_border(matrix, size):
    best = (-1, -1, None)
    if not matrix:
        return best
    for r in range(len(matrix) - size + 1):
        for c in range(len(matrix[0]) - size + 1):
            total = square_border_sum(matrix, r, c, size)
            if best[2] is None or total > best[2]:
                best = (r, c, total)
    return best
```

</div>

---

## שאלה 4: מבני נתונים וניהול הזמנות חדרים

### דרך הפתרון

שני טווחי שהייה חופפים אם כל התחלה מוקדמת מסוף הטווח האחר.

לאחר סינון החדרים לפי זמינות ומספר מיטות, מחשבים מחיר לכל התקופה ושומרים את כל החדרים בעלי המחיר המזערי.

### קוד הפתרון

<div dir="ltr">

```python
def is_room_available(rooms, bookings, room_id, start, end):
    if not any(r["id"] == room_id for r in rooms):
        return False
    for booking in bookings:
        if booking["room_id"] == room_id:
            if booking["start"] < end and start < booking["end"]:
                return False
    return True


def cheapest_available_rooms(rooms, bookings, guests, start, end):
    best = None
    result = []
    for room in rooms:
        if room["beds"] >= guests and is_room_available(rooms, bookings, room["id"], start, end):
            total = room["price"] * (end - start)
            if best is None or total < best:
                best = total
                result = [room["id"]]
            elif total == best:
                result.append(room["id"])
    return result, 0 if best is None else best
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert is_subsequence([2, 5, 2], [2, 8, 5, 7, 2])
    assert not is_subsequence([5, 2], [2, 5, 8])
    assert is_subsequence([4, 4], [4, 1, 4])
    assert not is_subsequence([4, 4], [4])
    assert is_subsequence([], [1, 2])
    assert not is_subsequence([1], [])
    assert extract_tags("Learn #Python, #SQL and #PYTHON!") == ["python", "sql"]
    assert extract_tags("#123 #_test #A_2 #x#Y") == ["a_2", "x", "y"]
    assert extract_tags("abc#Data-Science #data") == ["data"]
    assert extract_tags("Nothing # here") == []
    assert extract_tags("") == []
    matrix = [[1, 2, 3, 4], [5, 9, 1, 2], [3, 4, 5, 6], [7, 1, 2, 3]]
    assert square_border_sum(matrix, 0, 0, 3) == 24
    assert square_border_sum(matrix, 1, 1, 2) == 19
    assert square_border_sum(matrix, 1, 1, 1) == 9
    assert square_border_sum(matrix, 0, 0, 4) == 39
    assert best_square_border(matrix, 2) == (1, 0, 21)
    assert best_square_border(matrix, 3) == (0, 1, 35)
    assert best_square_border([[-8, -3], [-2, -5]], 1) == (1, 0, -2)
    assert best_square_border([[1, 1], [1, 1]], 1) == (0, 0, 1)
    assert best_square_border(matrix, 5) == (-1, -1, None)
    assert best_square_border([], 1) == (-1, -1, None)
    rooms = [{"id": i, "beds": b, "price": p} for i, b, p in [(101, 2, 300), (102, 4, 450), (103, 3, 350), (104, 3, 350)]]
    bookings = [{"room_id": i, "start": s, "end": e} for i, s, e in [(101, 2, 5), (102, 4, 8), (103, 1, 4), (103, 7, 9)]]
    assert is_room_available(rooms, bookings, 101, 5, 7)
    assert not is_room_available(rooms, bookings, 101, 4, 6)
    assert is_room_available(rooms, bookings, 103, 4, 7)
    assert not is_room_available(rooms, bookings, 999, 1, 3)
    assert cheapest_available_rooms(rooms, bookings, 3, 4, 7) == ([103, 104], 1050)
    assert cheapest_available_rooms(rooms, bookings, 2, 5, 7) == ([101], 600)
    assert cheapest_available_rooms(rooms, bookings, 4, 8, 10) == ([102], 900)
    assert cheapest_available_rooms(rooms, bookings, 5, 4, 7) == ([], 0)
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_020.md) | [כל המבחנים](README.md)

</div>
