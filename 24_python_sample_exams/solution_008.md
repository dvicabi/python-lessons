<div dir="rtl">

# פתרון מבחן דוגמה 008

[חזרה למבחן](exam_008.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בודקים את ההפרש בין שתי הספרות הימניות ומשווים אותו לתוצאה של המשך המספר.

עבור ספרה אחת אין זוג סמוך.

### קוד הפתרון

<div dir="ltr">

```python
def max_digit_gap(num):
    if num < 10:
        return 0
    gap = abs(num % 10 - (num // 10) % 10)
    return max(gap, max_digit_gap(num // 10))
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

מפרידים כל אירוע בנקודתיים הראשונות בלבד.

מסירים רווחים ומשווים את סוג האירוע ללא תלות בגודל האותיות, תוך שמירה על סדר ההודעות.

### קוד הפתרון

<div dir="ltr">

```python
def unique_log_messages(log_text, level):
    result = []
    for event in log_text.split("|"):
        if event.strip():
            kind, message = event.split(":", 1)
            message = message.strip()
            if kind.strip().lower() == level.strip().lower():
                if message and message not in result:
                    result.append(message)
    return result
```

</div>

---

## שאלה 3: מטריצות וסכום שכנים

### דרך הפתרון

סוכמים את התא וארבעת שכניו הקיימים.

בסריקת המטריצה שומרים את הסכום המרבי ואת כל המיקומים שמגיעים אליו, כולל במטריצה לא מלבנית.

### קוד הפתרון

<div dir="ltr">

```python
def cross_sum(matrix, row, col):
    total = matrix[row][col]
    for r, c in [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]:
        if 0 <= r < len(matrix) and 0 <= c < len(matrix[r]):
            total += matrix[r][c]
    return total


def max_cross_positions(matrix):
    best = None
    positions = []
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            value = cross_sum(matrix, r, c)
            if best is None or value > best:
                best = value
                positions = [(r, c)]
            elif value == best:
                positions.append((r, c))
    return positions
```

</div>

---

## שאלה 4: מבני נתונים וניהול מלאי

### דרך הפתרון

ממפים את המוצרים לפי מזהה ומחשבים את העלות.

לפני שינוי מלאי מאחדים כמויות חוזרות של אותו מוצר ובודקים את כל הדרישות, כך שלא תתבצע הפחתה חלקית.

### קוד הפתרון

<div dir="ltr">

```python
def order_total(products, orders, order_id):
    prices = {p["id"]: p["price"] for p in products}
    for order in orders:
        if order["id"] == order_id:
            return sum(prices[i] * q for i, q in order["items"])
    return -1


def fulfill_order(products, orders, order_id):
    catalog = {p["id"]: p for p in products}
    for order in orders:
        if order["id"] == order_id:
            required = {}
            for i, q in order["items"]:
                required[i] = required.get(i, 0) + q
            if any(catalog[i]["stock"] < q for i, q in required.items()):
                return False
            for i, q in required.items():
                catalog[i]["stock"] -= q
            return True
    return False
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert max_digit_gap(9074) == 9
    assert max_digit_gap(5282) == 6
    assert max_digit_gap(333) == 0
    assert max_digit_gap(0) == 0
    log = "INFO:boot| Error : disk full |ERROR:disk full|error:port:80|ERROR:  |INFO:ready"
    assert unique_log_messages(log, "error") == ["disk full", "port:80"]
    assert unique_log_messages(log, "INFO") == ["boot", "ready"]
    assert unique_log_messages("", "WARN") == []
    matrix = [[3, 1, 4], [2, 8], [5, 0, 6]]
    assert cross_sum(matrix, 1, 1) == 11
    assert cross_sum(matrix, 2, 2) == 6
    assert max_cross_positions(matrix) == [(2, 1)]
    assert max_cross_positions([[4, 4]]) == [(0, 0), (0, 1)]
    assert max_cross_positions([[-5], [-2, -1]]) == [(1, 1)]
    assert max_cross_positions([[], []]) == []
    products = [{"id": 101, "price": 90, "stock": 5}, {"id": 102, "price": 40, "stock": 3}, {"id": 103, "price": 20, "stock": 10}]
    orders = [{"id": 501, "items": [(101, 2), (103, 3)]}, {"id": 502, "items": [(102, 2), (102, 2)]}, {"id": 503, "items": []}]
    assert order_total(products, orders, 501) == 240
    assert order_total(products, orders, 502) == 160
    assert order_total(products, orders, 503) == 0
    assert order_total(products, orders, 999) == -1
    assert not fulfill_order(products, orders, 502)
    assert [p["stock"] for p in products] == [5, 3, 10]
    assert fulfill_order(products, orders, 501)
    assert [p["stock"] for p in products] == [3, 3, 7]
    assert not fulfill_order(products, orders, 999)
    assert fulfill_order(products, orders, 503)
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_008.md) | [כל המבחנים](README.md)

</div>
