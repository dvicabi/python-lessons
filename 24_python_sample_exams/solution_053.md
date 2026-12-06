<div dir="rtl">

# פתרון מבחן דוגמה 053

[חזרה למבחן](exam_053.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וספרות יחידאיות

### דרך הפתרון

סופרים ברקורסיה את מופעי כל ספרה.

בודקים את עשר הספרות האפשריות בסדר עולה באמצעות פונקציית עזר נוספת.

הספירה עבור המספר 0 מטופלת כמקרה של ספרה אחת.

### קוד הפתרון

<div dir="ltr">

```python
def smallest_single_digit(num):
    def count(value, digit):
        if value < 10:
            return int(value == digit)
        return int(value % 10 == digit) + count(value // 10, digit)

    def find(digit):
        if digit == 10:
            return -1
        if count(num, digit) == 1:
            return digit
        return find(digit + 1)

    return find(0)
```

</div>

---

## שאלה 2: מחרוזות ונרמול מספרים עשרוניים

### דרך הפתרון

מפרידים את הסימן ואת שני חלקי המספר ובודקים שכל החלקים מכילים ספרות תקינות.

מסירים אפסים באמצעות פעולות מחרוזת בלבד.

מחזירים מינוס רק אם נותר ערך שאינו אפס.

### קוד הפתרון

<div dir="ltr">

```python
def normalize_decimal_text(text):
    negative = text.startswith("-")
    if text.startswith(("+", "-")):
        text = text[1:]
    parts = text.split(".")
    if len(parts) > 2 or any(not p or any(c not in "0123456789" for c in p) for p in parts):
        return None
    whole = parts[0].lstrip("0") or "0"
    fraction = parts[1].rstrip("0") if len(parts) == 2 else ""
    result = whole + ("." + fraction if fraction else "")
    if negative and result != "0":
        result = "-" + result
    return result
```

</div>

---

## שאלה 3: מטריצות ואיתור אזור שינויים

### דרך הפתרון

משווים שורה אחת בכל פעם ומחזירים את האינדקסים שבהם נמצאו הבדלים.

בסריקה הכוללת מעדכנים את ארבעת גבולות המלבן ואת מספר התאים השונים בפועל.

בודקים תחילה התאמת ממדים.

### קוד הפתרון

<div dir="ltr">

```python
def changed_columns_in_row(first, second, row):
    return [c for c in range(len(first[row])) if first[row][c] != second[row][c]]


def change_bounding_box(first, second):
    if len(first) != len(second):
        return None
    if first and len(first[0]) != len(second[0]):
        return None
    top = left = bottom = right = -1
    count = 0
    for r in range(len(first)):
        cols = changed_columns_in_row(first, second, r)
        if cols:
            if count == 0:
                top, left, right = r, cols[0], cols[-1]
            else:
                left = min(left, cols[0])
                right = max(right, cols[-1])
            bottom = r
            count += len(cols)
    return top, left, bottom, right, count
```

</div>

---

## שאלה 4: מבני נתונים ותכנון נסיעה עם החלפה

### דרך הפתרון

מאתרים קווים ישירים לפי כיוון הנסיעה.

בודקים תחילה נסיעות ישירות ולאחר מכן זוגות קווים ותחנות ביניים לפי סדר המאגר.

מעדכנים רק אם המחיר קטן ממש, ולכן נשמרים כל כללי השוויון.

### קוד הפתרון

<div dir="ltr">

```python
def direct_line_ids(lines, origin, destination):
    result = []
    for line in lines:
        stops = line["stops"]
        if origin in stops and destination in stops:
            if stops.index(origin) < stops.index(destination):
                result.append(line["id"])
    return result


def cheapest_trip(stops, lines, origin, destination):
    ids = {stop["id"] for stop in stops}
    if origin == destination or origin not in ids or destination not in ids:
        return None
    best = None
    direct = direct_line_ids(lines, origin, destination)
    for line in lines:
        if line["id"] in direct:
            if best is None or line["fare"] < best[2]:
                best = ([line["id"]], -1, line["fare"])
    for first in lines:
        for second in lines:
            if first["id"] != second["id"]:
                for stop in stops:
                    middle = stop["id"]
                    if middle not in (origin, destination):
                        if first["id"] in direct_line_ids(lines, origin, middle) and second["id"] in direct_line_ids(lines, middle, destination):
                            price = first["fare"] + second["fare"]
                            if best is None or price < best[2]:
                                best = ([first["id"], second["id"]], middle, price)
    return best
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (smallest_single_digit(12321)) == (3)
    assert (smallest_single_digit(10023)) == (1)
    assert (smallest_single_digit(7708)) == (0)
    assert (smallest_single_digit(9090)) == (-1)
    assert (smallest_single_digit(777)) == (-1)
    assert (smallest_single_digit(0)) == (0)
    assert (smallest_single_digit(8)) == (8)
    assert (smallest_single_digit(22134)) == (1)
    assert (normalize_decimal_text("00012.3400")) == ("12.34")
    assert (normalize_decimal_text("-000.500")) == ("-0.5")
    assert (normalize_decimal_text("+0012")) == ("12")
    assert (normalize_decimal_text("-000.000")) == ("0")
    assert (normalize_decimal_text("000")) == ("0")
    assert (normalize_decimal_text("12.000")) == ("12")
    assert (normalize_decimal_text(".5")) == (None)
    assert (normalize_decimal_text("2.")) == (None)
    assert (normalize_decimal_text("1e3")) == (None)
    assert (normalize_decimal_text(" 3")) == (None)
    assert (normalize_decimal_text("")) == (None)
    first = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 0, 1, 2]]
    second = [[1, 2, 0, 4], [5, 6, 7, 8], [9, 0, 9, 2]]
    assert (changed_columns_in_row(first, second, 0)) == ([2])
    assert (changed_columns_in_row(first, second, 1)) == ([])
    assert (changed_columns_in_row(first, second, 2)) == ([2])
    assert (changed_columns_in_row([[1, 2]], [[3, 4]], 0)) == ([0, 1])
    assert (changed_columns_in_row([[]], [[]], 0)) == ([])
    assert (change_bounding_box([[1, 2, 3, 4], [5, 6, 7, 8], [9, 0, 1, 2]], [[1, 2, 0, 4], [5, 6, 7, 8], [9, 0, 9, 2]])) == ((0, 2, 2, 2, 2))
    assert (change_bounding_box([[1, 2], [3, 4]], [[1, 8], [9, 4]])) == ((0, 0, 1, 1, 2))
    assert (change_bounding_box([[7]], [[8]])) == ((0, 0, 0, 0, 1))
    assert (change_bounding_box([[1, 2]], [[1, 2]])) == ((-1, -1, -1, -1, 0))
    assert (change_bounding_box([[1]], [[1, 2]])) == (None)
    assert (change_bounding_box([], [])) == ((-1, -1, -1, -1, 0))
    assert (change_bounding_box([[], []], [[], []])) == ((-1, -1, -1, -1, 0))
    stops = [ {"id": 1, "name": "Central"}, {"id": 2, "name": "Museum"}, {"id": 3, "name": "Park"}, {"id": 4, "name": "Library"}, {"id": 5, "name": "Market"} ]
    lines = [ {"id": 10, "stops": [1, 2, 3], "fare": 4}, {"id": 20, "stops": [3, 4, 5], "fare": 5}, {"id": 30, "stops": [1, 4, 5], "fare": 10}, {"id": 40, "stops": [2, 4], "fare": 3} ]
    assert (direct_line_ids(lines, 1, 3)) == ([10])
    assert (direct_line_ids(lines, 1, 5)) == ([30])
    assert (direct_line_ids(lines, 2, 4)) == ([40])
    assert (direct_line_ids(lines, 4, 1)) == ([])
    assert (direct_line_ids(lines, 3, 3)) == ([])
    assert (direct_line_ids(lines, 9, 1)) == ([])
    assert (cheapest_trip(stops, lines, 1, 5)) == (([10, 20], 3, 9))
    assert (cheapest_trip(stops, lines, 1, 4)) == (([10, 40], 2, 7))
    assert (cheapest_trip(stops, lines, 2, 4)) == (([40], -1, 3))
    assert (cheapest_trip(stops, lines, 1, 3)) == (([10], -1, 4))
    assert (cheapest_trip(stops, lines, 3, 5)) == (([20], -1, 5))
    assert (cheapest_trip(stops, lines, 5, 1)) == (None)
    assert (cheapest_trip(stops, lines, 1, 1)) == (None)
    assert (cheapest_trip(stops, lines, 9, 5)) == (None)
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_053.md) | [כל המבחנים](README.md)

</div>
