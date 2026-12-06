<div dir="rtl">

# פתרון מבחן דוגמה 038

[חזרה למבחן](exam_038.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מחלקים את שני המספרים ב־10 בכל קריאה ושומרים את ההעברה מהעמודה הקודמת.

גם העברה מהעמודה האחרונה נספרת.

### קוד הפתרון

<div dir="ltr">

```python
def count_addition_carries(first, second):
    def scan(a, b, carry):
        if a == 0 and b == 0:
            return 0
        next_carry = (a % 10 + b % 10 + carry) // 10
        return next_carry + scan(a // 10, b // 10, next_carry)
    return scan(first, second, 0)
```

</div>

---

## שאלה 2: מחרוזות ואימות תאריכים

### דרך הפתרון

בודקים את המבנה ואת הספרות לפני ההמרה למספרים.

משתמשים ברשימת אורכי החודשים ומחשבים אם השנה מעוברת לפי כללי החלוקה.

### קוד הפתרון

<div dir="ltr">

```python
def normalize_calendar_date(text):
    parts = text.split("/")
    if len(parts) != 3:
        return ""
    day, month, year = parts
    if [len(day), len(month), len(year)] != [2, 2, 4]:
        return ""
    if any(c not in "0123456789" for c in day + month + year):
        return ""
    d, m, y = int(day), int(month), int(year)
    if y == 0 or not 1 <= m <= 12:
        return ""
    leap = y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)
    days = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if not 1 <= d <= days[m - 1]:
        return ""
    return year + "-" + month + "-" + day
```

</div>

---

## שאלה 3: מטריצות וסכומי אזורים

### דרך הפתרון

סוכמים רק את התאים בתוך המלבן.

בודקים את כל מיקומי ההתחלה החוקיים ומעדכנים רק כאשר הסכום גדול ממש מהשיא, כך שבשוויון המיקום הראשון נשמר.

### קוד הפתרון

<div dir="ltr">

```python
def rectangle_sum(matrix, row, col, height, width):
    total = 0
    for r in range(row, row + height):
        for c in range(col, col + width):
            total += matrix[r][c]
    return total


def best_rectangle(matrix, height, width):
    best = (-1, -1, None)
    if not matrix or not matrix[0]:
        return best
    for r in range(len(matrix) - height + 1):
        for c in range(len(matrix[0]) - width + 1):
            total = rectangle_sum(matrix, r, c, height, width)
            if best[2] is None or total > best[2]:
                best = (r, c, total)
    return best
```

</div>

---

## שאלה 4: מבני נתונים וניהול מקומות בטיסות

### דרך הפתרון

מחשבים את הקיבולת הפנויה לפי הזמנות מאושרות בלבד.

עוברים על ההזמנות הממתינות לפי סדרן, ומעדכנים את המצב רק אם ניתן לאשר את ההזמנה כולה.

החישוב הבא כבר מתחשב בעדכון.

### קוד הפתרון

<div dir="ltr">

```python
def free_flight_seats(flights, bookings, flight_id):
    flight = next((f for f in flights if f["id"] == flight_id), None)
    if flight is None:
        return -1
    occupied = sum(b["passengers"] for b in bookings
                   if b["flight_id"] == flight_id and b["status"] == "confirmed")
    return flight["capacity"] - occupied


def approve_pending_bookings(flights, bookings):
    approved = []
    waiting = []
    for booking in bookings:
        if booking["status"] == "pending":
            free = free_flight_seats(flights, bookings, booking["flight_id"])
            if free >= booking["passengers"]:
                booking["status"] = "confirmed"
                approved.append(booking["id"])
            else:
                waiting.append(booking["id"])
    return approved, waiting
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (count_addition_carries(123, 456)) == (0), "count_addition_carries example 1"
    assert (count_addition_carries(58, 67)) == (2), "count_addition_carries example 2"
    assert (count_addition_carries(999, 1)) == (3), "count_addition_carries example 3"
    assert (count_addition_carries(95, 5)) == (2), "count_addition_carries example 4"
    assert (count_addition_carries(109, 1)) == (1), "count_addition_carries example 5"
    assert (count_addition_carries(0, 0)) == (0), "count_addition_carries example 6"
    assert (normalize_calendar_date("29/02/2024")) == ("2024-02-29"), "normalize_calendar_date example 7"
    assert (normalize_calendar_date("29/02/1900")) == (""), "normalize_calendar_date example 8"
    assert (normalize_calendar_date("29/02/2000")) == ("2000-02-29"), "normalize_calendar_date example 9"
    assert (normalize_calendar_date("31/04/2026")) == (""), "normalize_calendar_date example 10"
    assert (normalize_calendar_date("01/12/0001")) == ("0001-12-01"), "normalize_calendar_date example 11"
    assert (normalize_calendar_date("1/12/2026")) == (""), "normalize_calendar_date example 12"
    assert (normalize_calendar_date("00/01/2026")) == (""), "normalize_calendar_date example 13"
    assert (normalize_calendar_date("01/01/0000")) == (""), "normalize_calendar_date example 14"
    assert (normalize_calendar_date("")) == (""), "normalize_calendar_date example 15"
    matrix = [ [2, -1, 4, 0], [3,  5, 1, 2], [0,  6, 2, 1] ]
    assert (rectangle_sum(matrix, 0, 0, 2, 2)) == (9), "rectangle_sum example 16"
    assert (rectangle_sum(matrix, 1, 1, 2, 2)) == (14), "rectangle_sum example 17"
    assert (rectangle_sum(matrix, 0, 2, 3, 1)) == (7), "rectangle_sum example 18"
    assert (rectangle_sum(matrix, 2, 3, 1, 1)) == (1), "rectangle_sum example 19"
    assert (best_rectangle(matrix, 2, 2)) == ((1, 0, 14)), "best_rectangle example 20"
    assert (best_rectangle(matrix, 1, 3)) == ((1, 0, 9)), "best_rectangle example 21"
    assert (best_rectangle([[-3, -2], [-4, -5]], 1, 1)) == ((0, 1, -2)), "best_rectangle example 22"
    assert (best_rectangle([[1, 1], [1, 1]], 1, 2)) == ((0, 0, 2)), "best_rectangle example 23"
    assert (best_rectangle(matrix, 4, 1)) == ((-1, -1, None)), "best_rectangle example 24"
    assert (best_rectangle([], 1, 1)) == ((-1, -1, None)), "best_rectangle example 25"
    flights = [ {"id": 11, "destination": "Rome", "capacity": 8}, {"id": 12, "destination": "Paris", "capacity": 5}, {"id": 13, "destination": "Berlin", "capacity": 3} ]
    bookings = [ {"id": 101, "flight_id": 11, "passengers": 4, "status": "confirmed"}, {"id": 102, "flight_id": 11, "passengers": 3, "status": "pending"}, {"id": 103, "flight_id": 11, "passengers": 2, "status": "pending"}, {"id": 104, "flight_id": 12, "passengers": 5, "status": "cancelled"}, {"id": 105, "flight_id": 12, "passengers": 5, "status": "pending"}, {"id": 106, "flight_id": 13, "passengers": 4, "status": "pending"} ]
    assert (free_flight_seats(flights, bookings, 11)) == (4), "free_flight_seats example 26"
    assert (free_flight_seats(flights, bookings, 12)) == (5), "free_flight_seats example 27"
    assert (free_flight_seats(flights, bookings, 13)) == (3), "free_flight_seats example 28"
    assert (free_flight_seats(flights, bookings, 99)) == (-1), "free_flight_seats example 29"
    assert (approve_pending_bookings(flights, bookings)) == (([102, 105], [103, 106])), "approve_pending_bookings example 30"
    assert (free_flight_seats(flights, bookings, 11)) == (1), "free_flight_seats example 31"
    assert (free_flight_seats(flights, bookings, 12)) == (0), "free_flight_seats example 32"
    assert (approve_pending_bookings(flights, bookings)) == (([], [103, 106])), "approve_pending_bookings example 33"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_038.md) | [כל המבחנים](README.md)

</div>
