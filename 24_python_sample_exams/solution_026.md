<div dir="rtl">

# פתרון מבחן דוגמה 026

[חזרה למבחן](exam_026.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

שומרים את השיא האחרון ומקדמים את האינדקס בקריאה רקורסיבית.

ערך השווה לשיא אינו שיא חדש, ובתחילת הסריקה עדיין אין שיא.

### קוד הפתרון

<div dir="ltr">

```python
def count_new_records(numbers):
    def scan(i, best):
        if i == len(numbers):
            return 0
        if best is None or numbers[i] > best:
            return 1 + scan(i + 1, numbers[i])
        return scan(i + 1, best)

    return scan(0, None)
```

</div>

---

## שאלה 2: מחרוזות ופענוח תווים

### דרך הפתרון

סורקים את המחרוזת פעם אחת ומטפלים בצמד תווים המתחיל בלוכסן הפוך.

צירוף מוכר מוחלף בתו המתאים, וצירוף לא מוכר נשמר בשלמותו.

### קוד הפתרון

<div dir="ltr">

```python
def decode_escaped_text(text):
    mapping = {"n": "\n", "t": "\t", "\\": "\\"}
    result = []
    i = 0
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text):
            following = text[i + 1]
            result.append(mapping.get(following, "\\" + following))
            i += 2
        else:
            result.append(text[i])
            i += 1
    return "".join(result)
```

</div>

---

## שאלה 3: מטריצות וסריקה בצורת זיגזג

### דרך הפתרון

מחשבים את השורה בחלוקה שלמה ואת העמודה בשארית.

בשורה אי זוגית הופכים את העמודה.

בסעיף ב משתמשים בחישוב המיקום עבור שתי המטריצות באותו אינדקס סריקה.

### קוד הפתרון

<div dir="ltr">

```python
def zigzag_coordinates(rows, cols, index):
    if rows <= 0 or cols <= 0 or not 0 <= index < rows * cols:
        return -1, -1
    row, col = divmod(index, cols)
    if row % 2 == 1:
        col = cols - 1 - col
    return row, col


def reshape_zigzag(matrix, new_rows, new_cols):
    if not matrix or not matrix[0] or new_rows <= 0 or new_cols <= 0:
        return []
    rows, cols = len(matrix), len(matrix[0])
    if rows * cols != new_rows * new_cols:
        return []
    result = [[0] * new_cols for r in range(new_rows)]
    for index in range(rows * cols):
        r, c = zigzag_coordinates(rows, cols, index)
        nr, nc = zigzag_coordinates(new_rows, new_cols, index)
        result[nr][nc] = matrix[r][c]
    return result
```

</div>

---

## שאלה 4: מבני נתונים וניהול חניון

### דרך הפתרון

ממירים את משך החניה למספר שעות מעוגל כלפי מעלה באמצעות חשבון שלם.

מחשבים מחיר לכל ביקור ומצטברים תשלומים לכל רכב לפי סדר הופעתו.

### קוד הפתרון

<div dir="ltr">

```python
def parking_fee(rates, visit):
    rate = next((r for r in rates if r["id"] == visit["type"]), None)
    if rate is None:
        return -1
    duration = visit["end"] - visit["start"]
    if duration == 0:
        return 0
    hours = (duration + 59) // 60
    return rate["first"] + (hours - 1) * rate["extra"]


def parking_revenue_report(rates, visits):
    totals = {}
    for visit in visits:
        plate = visit["plate"]
        totals[plate] = totals.get(plate, 0) + parking_fee(rates, visit)
    highest = max(totals.values(), default=0)
    leaders = [plate for plate in totals if highest > 0 and totals[plate] == highest]
    return totals, leaders
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (count_new_records([4, 2, 7, 7, 9, 1, 12])) == (4), "count_new_records example 1"
    assert (count_new_records([-5, -8, -2, -1])) == (3), "count_new_records example 2"
    assert (count_new_records([6, 5, 4])) == (1), "count_new_records example 3"
    assert (count_new_records([3, 3, 3])) == (1), "count_new_records example 4"
    assert (count_new_records([])) == (0), "count_new_records example 5"
    assert (decode_escaped_text(r"Hello\nWorld")) == ("Hello\nWorld"), "decode_escaped_text example 6"
    assert (decode_escaped_text(r"A\tB")) == ("A\tB"), "decode_escaped_text example 7"
    assert (decode_escaped_text(r"\\n")) == (r"\n"), "decode_escaped_text example 8"
    assert (decode_escaped_text(r"X\qY")) == (r"X\qY"), "decode_escaped_text example 9"
    assert (decode_escaped_text("end\\")) == ("end\\"), "decode_escaped_text example 10"
    assert (decode_escaped_text("")) == (""), "decode_escaped_text example 11"
    matrix = [ [8, 3, 1], [4, 6, 2], [7, 9, 5] ]
    assert (zigzag_coordinates(3, 3, 0)) == ((0, 0)), "zigzag_coordinates example 12"
    assert (zigzag_coordinates(3, 3, 3)) == ((1, 2)), "zigzag_coordinates example 13"
    assert (zigzag_coordinates(3, 3, 5)) == ((1, 0)), "zigzag_coordinates example 14"
    assert (zigzag_coordinates(3, 3, 8)) == ((2, 2)), "zigzag_coordinates example 15"
    assert (zigzag_coordinates(2, 4, 5)) == ((1, 2)), "zigzag_coordinates example 16"
    assert (zigzag_coordinates(3, 3, 9)) == ((-1, -1)), "zigzag_coordinates example 17"
    assert (zigzag_coordinates(0, 3, 0)) == ((-1, -1)), "zigzag_coordinates example 18"
    assert (reshape_zigzag(matrix, 1, 9)) == ([[8, 3, 1, 2, 6, 4, 7, 9, 5]]), "reshape_zigzag example 19"
    assert (reshape_zigzag([[1, 2, 3], [4, 5, 6]], 3, 2)) == ([[1, 2], [6, 3], [5, 4]]), "reshape_zigzag example 20"
    assert (reshape_zigzag([[1, 2], [3, 4]], 2, 2)) == ([[1, 2], [3, 4]]), "reshape_zigzag example 21"
    assert (reshape_zigzag(matrix, 2, 5)) == ([]), "reshape_zigzag example 22"
    assert (reshape_zigzag([], 1, 1)) == ([]), "reshape_zigzag example 23"
    rates = [ {"id": 1, "first": 12, "extra": 5}, {"id": 2, "first": 20, "extra": 8}, {"id": 3, "first": 8, "extra": 3} ]
    visits = [ {"plate": "A12", "type": 1, "start": 0, "end": 60}, {"plate": "B34", "type": 2, "start": 10, "end": 131}, {"plate": "A12", "type": 1, "start": 200, "end": 261}, {"plate": "C56", "type": 3, "start": 80, "end": 80}, {"plate": "B34", "type": 2, "start": 300, "end": 330} ]
    assert (parking_fee(rates, visits[0])) == (12), "parking_fee example 24"
    assert (parking_fee(rates, visits[1])) == (36), "parking_fee example 25"
    assert (parking_fee(rates, visits[2])) == (17), "parking_fee example 26"
    assert (parking_fee(rates, visits[3])) == (0), "parking_fee example 27"
    assert (parking_fee(rates, visits[4])) == (20), "parking_fee example 28"
    assert (parking_revenue_report(rates, visits)) == (({"A12": 29, "B34": 56, "C56": 0}, ["B34"])), "parking_revenue_report example 29"
    assert (parking_revenue_report(rates, [visits[3]])) == (({"C56": 0}, [])), "parking_revenue_report example 30"
    assert (parking_revenue_report(rates, [])) == (({}, [])), "parking_revenue_report example 31"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_026.md) | [כל המבחנים](README.md)

</div>
