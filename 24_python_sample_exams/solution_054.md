<div dir="rtl">

# פתרון מבחן דוגמה 054

[חזרה למבחן](exam_054.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וחישוב אפסים בסוף עצרת

### דרך הפתרון

מספר גורמי ה־5 בעצרת מתקבל מחלוקה שלמה של המספר ב־5 ומחיבור אותה ספירה עבור המנה.

כאשר המספר קטן מ־5 אין גורמים נוספים.

### קוד הפתרון

<div dir="ltr">

```python
def factorial_trailing_zeros(n):
    if n < 5:
        return 0
    return n // 5 + factorial_trailing_zeros(n // 5)
```

</div>

---

## שאלה 2: מחרוזות ופענוח ביטויים לוגיים

### דרך הפתרון

מפצלים את הביטוי לרכיבים ובודקים את מבנה הערכים והפעולות.

מפעילים כל פעולה על התוצאה המצטברת לפי הסדר, ללא שימוש בהערכת קוד מתוך מחרוזת.

### קוד הפתרון

<div dir="ltr">

```python
def evaluate_boolean_text(text):
    parts = text.split()
    if not parts or len(parts) % 2 == 0 or parts[0] not in ("0", "1"):
        return None
    value = parts[0] == "1"
    for i in range(1, len(parts), 2):
        op, token = parts[i], parts[i + 1]
        if token not in ("0", "1"):
            return None
        other = token == "1"
        if op == "AND":
            value = value and other
        elif op == "OR":
            value = value or other
        elif op == "XOR":
            value = value != other
        else:
            return None
    return value
```

</div>

---

## שאלה 3: רשימות וסימולציית בחירה מעגלית

### דרך הפתרון

מצמצמים את מספר הצעדים באמצעות שארית חלוקה במספר המשתתפים הפעילים.

סורקים באופן מעגלי וסופרים רק משתתפים פעילים.

לאחר כל בחירה מסמנים את המשתתף כלא פעיל ומתחילים מהמיקום הבא.

### קוד הפתרון

<div dir="ltr">

```python
def next_active_index(active, start, steps):
    count = sum(active)
    if count == 0:
        return -1
    remaining = (steps - 1) % count + 1
    i = start
    while remaining > 0:
        if active[i]:
            remaining -= 1
            if remaining == 0:
                return i
        i = (i + 1) % len(active)


def circular_elimination_order(n, steps):
    active = [True] * n
    result = []
    start = 0
    for unused in range(n):
        i = next_active_index(active, start, steps)
        result.append(i)
        active[i] = False
        start = (i + 1) % n
    return result
```

</div>

---

## שאלה 4: מבני נתונים וניהול החזרות מוצרים

### דרך הפתרון

מאתרים את הקבלה ואת המוצר ומחשבים כמה יחידות כבר הוחזרו.

בסימולציה שומרים רשימת החזרות מקומית, כך שבקשה מוצלחת משפיעה על הבאות בלי לשנות את הנתונים המקוריים.

### קוד הפתרון

<div dir="ltr">

```python
def calculate_return_refund(receipts, previous_returns, receipt_id, product_id, quantity):
    receipt = next((r for r in receipts if r["id"] == receipt_id), None)
    if receipt is None:
        return None
    item = next((x for x in receipt["items"] if x["product_id"] == product_id), None)
    if item is None:
        return None
    returned = sum(r["quantity"] for r in previous_returns
                   if r["receipt_id"] == receipt_id and r["product_id"] == product_id)
    if returned + quantity > item["quantity"]:
        return None
    return quantity * item["unit_price"]


def process_return_requests(receipts, previous_returns, requests):
    history = list(previous_returns)
    customers = {r["id"]: r["customer"] for r in receipts}
    totals = {}
    rejected = []
    for request in requests:
        r, p, q = request["receipt_id"], request["product_id"], request["quantity"]
        refund = calculate_return_refund(receipts, history, r, p, q)
        if refund is None:
            rejected.append(request["id"])
        else:
            name = customers[r]
            totals[name] = totals.get(name, 0) + refund
            history.append({"receipt_id": r, "product_id": p, "quantity": q})
    return totals, rejected
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (factorial_trailing_zeros(0)) == (0)
    assert (factorial_trailing_zeros(4)) == (0)
    assert (factorial_trailing_zeros(5)) == (1)
    assert (factorial_trailing_zeros(10)) == (2)
    assert (factorial_trailing_zeros(24)) == (4)
    assert (factorial_trailing_zeros(25)) == (6)
    assert (factorial_trailing_zeros(100)) == (24)
    assert (factorial_trailing_zeros(125)) == (31)
    assert (factorial_trailing_zeros(1000)) == (249)
    assert (evaluate_boolean_text("1 AND 0 OR 1")) == (True)
    assert (evaluate_boolean_text("1 OR 0 AND 0")) == (False)
    assert (evaluate_boolean_text("1 XOR 1 XOR 1")) == (True)
    assert (evaluate_boolean_text("0")) == (False)
    assert (evaluate_boolean_text("  1   AND   1  ")) == (True)
    assert (evaluate_boolean_text("1 and 0")) == (None)
    assert (evaluate_boolean_text("1 OR")) == (None)
    assert (evaluate_boolean_text("1 0")) == (None)
    assert (evaluate_boolean_text("")) == (None)
    assert (evaluate_boolean_text("2 XOR 1")) == (None)
    assert (next_active_index([True, False, True, True], 0, 2)) == (2)
    assert (next_active_index([True, False, True, True], 1, 1)) == (2)
    assert (next_active_index([True, False, True, True], 3, 3)) == (2)
    assert (next_active_index([False, True, False], 2, 8)) == (1)
    assert (next_active_index([False, False], 0, 3)) == (-1)
    assert (next_active_index([], 0, 1)) == (-1)
    assert (circular_elimination_order(5, 2)) == ([1, 3, 0, 4, 2])
    assert (circular_elimination_order(7, 3)) == ([2, 5, 1, 6, 4, 0, 3])
    assert (circular_elimination_order(4, 1)) == ([0, 1, 2, 3])
    assert (circular_elimination_order(3, 5)) == ([1, 2, 0])
    assert (circular_elimination_order(1, 10)) == ([0])
    assert (circular_elimination_order(0, 2)) == ([])
    receipts = [ {"id": 101, "customer": "Dana", "items": [{"product_id": 1, "quantity": 4, "unit_price": 12}, {"product_id": 2, "quantity": 2, "unit_price": 25}]}, {"id": 102, "customer": "Avi", "items": [{"product_id": 1, "quantity": 1, "unit_price": 15}, {"product_id": 3, "quantity": 3, "unit_price": 10}]}, {"id": 103, "customer": "Dana", "items": [{"product_id": 2, "quantity": 1, "unit_price": 30}]} ]
    previous_returns = [ {"receipt_id": 101, "product_id": 1, "quantity": 1}, {"receipt_id": 102, "product_id": 3, "quantity": 2} ]
    requests = [ {"id": 201, "receipt_id": 101, "product_id": 1, "quantity": 2}, {"id": 202, "receipt_id": 101, "product_id": 1, "quantity": 2}, {"id": 203, "receipt_id": 102, "product_id": 3, "quantity": 1}, {"id": 204, "receipt_id": 103, "product_id": 2, "quantity": 1}, {"id": 205, "receipt_id": 999, "product_id": 1, "quantity": 1}, {"id": 206, "receipt_id": 101, "product_id": 2, "quantity": 1}, {"id": 207, "receipt_id": 102, "product_id": 2, "quantity": 1} ]
    assert (calculate_return_refund(receipts, previous_returns, 101, 1, 3)) == (36)
    assert (calculate_return_refund(receipts, previous_returns, 101, 1, 4)) == (None)
    assert (calculate_return_refund(receipts, previous_returns, 102, 3, 1)) == (10)
    assert (calculate_return_refund(receipts, previous_returns, 102, 3, 2)) == (None)
    assert (calculate_return_refund(receipts, previous_returns, 103, 2, 1)) == (30)
    assert (calculate_return_refund(receipts, previous_returns, 999, 1, 1)) == (None)
    assert (calculate_return_refund(receipts, previous_returns, 102, 2, 1)) == (None)
    assert (process_return_requests(receipts, previous_returns, requests)) == (({"Dana": 79, "Avi": 10}, [202, 205, 207]))
    assert (process_return_requests(receipts, previous_returns, [requests[0], requests[1]])) == (({"Dana": 24}, [202]))
    assert (process_return_requests(receipts, previous_returns, [])) == (({}, []))
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_054.md) | [כל המבחנים](README.md)

</div>
