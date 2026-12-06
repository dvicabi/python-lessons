<div dir="rtl">

# פתרון מבחן דוגמה 057

[חזרה למבחן](exam_057.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וחיפוש שורש שלם

### דרך הפתרון

מחפשים את המספר השלם הגדול ביותר שריבועו אינו עולה על הקלט.

בכל קריאה בודקים את אמצע התחום וממשיכים רק למחצית המתאימה.

שומרים את הגבול התחתון התקין בתנאי העצירה.

### קוד הפתרון

<div dir="ltr">

```python
def integer_square_root(n):
    def search(low, high):
        if low == high:
            return low
        mid = (low + high + 1) // 2
        if mid * mid <= n:
            return search(mid, high)
        return search(low, mid - 1)
    return search(0, n)
```

</div>

---

## שאלה 2: מחרוזות ואימות קודי צבעים

### דרך הפתרון

מסירים סולמית אחת אם קיימת ומוודאים שהאורך מתאים ושכל התווים הקסדצימליים.

עבור קוד מקוצר משכפלים כל תו בנפרד ומחזירים את הקוד באותיות גדולות.

### קוד הפתרון

<div dir="ltr">

```python
def normalize_hex_color(text):
    value = text[1:] if text.startswith("#") else text
    if len(value) not in (3, 6) or any(c not in "0123456789abcdefABCDEF" for c in value):
        return None
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    return "#" + value.upper()
```

</div>

---

## שאלה 3: מטריצות וחיפוש ריבועים אחידים

### דרך הפתרון

בודקים את גודל הריבוע ואת גבולותיו לפני גישה לתאים.

משווים את כל ערכיו לערך הפינה.

בסריקה הכוללת בודקים גדלים אפשריים ומשמרים את המיקום הראשון בשוויון.

### קוד הפתרון

<div dir="ltr">

```python
def is_uniform_square(matrix, row, col, size):
    if not matrix or size <= 0 or row < 0 or col < 0:
        return False
    if row + size > len(matrix) or col + size > len(matrix[0]):
        return False
    value = matrix[row][col]
    for r in range(row, row + size):
        for c in range(col, col + size):
            if matrix[r][c] != value:
                return False
    return True


def largest_uniform_square(matrix):
    best = (-1, -1, 0)
    if not matrix or not matrix[0]:
        return best
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            size = best[2] + 1
            while is_uniform_square(matrix, r, c, size):
                best = (r, c, size)
                size += 1
    return best
```

</div>

---

## שאלה 4: מבני נתונים וניהול כרטיסי מתנה

### דרך הפתרון

מתכננים את התשלום לפי סדר הכרטיסים של הלקוח בלי לשנות את היתרות.

רק אם מלוא הסכום כוסה מחייבים את הכרטיסים.

כך כישלון אינו גורם לחיוב חלקי.

### קוד הפתרון

<div dir="ltr">

```python
def gift_card_payment_plan(cards, customer_id, amount):
    plan = []
    remaining = amount
    for card in cards:
        if card["owner"] == customer_id and remaining > 0:
            charge = min(remaining, card["balance"])
            if charge > 0:
                plan.append((card["id"], charge))
                remaining -= charge
    return plan if remaining == 0 else None


def process_gift_card_payments(cards, purchases):
    catalog = {card["id"]: card for card in cards}
    approved = []
    rejected = []
    for purchase in purchases:
        plan = gift_card_payment_plan(cards, purchase["customer"], purchase["amount"])
        if plan is None:
            rejected.append(purchase["id"])
        else:
            for card_id, charge in plan:
                catalog[card_id]["balance"] -= charge
            approved.append(purchase["id"])
    return approved, rejected
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (integer_square_root(0)) == (0)
    assert (integer_square_root(1)) == (1)
    assert (integer_square_root(2)) == (1)
    assert (integer_square_root(15)) == (3)
    assert (integer_square_root(16)) == (4)
    assert (integer_square_root(17)) == (4)
    assert (integer_square_root(99)) == (9)
    assert (integer_square_root(100)) == (10)
    assert (integer_square_root(1000000)) == (1000)
    assert (normalize_hex_color("abc")) == ("#AABBCC")
    assert (normalize_hex_color("#3af")) == ("#33AAFF")
    assert (normalize_hex_color("00ff7e")) == ("#00FF7E")
    assert (normalize_hex_color("#123ABC")) == ("#123ABC")
    assert (normalize_hex_color("#000")) == ("#000000")
    assert (normalize_hex_color("#1234")) == (None)
    assert (normalize_hex_color("#ggg")) == (None)
    assert (normalize_hex_color("##123")) == (None)
    assert (normalize_hex_color(" abc")) == (None)
    assert (normalize_hex_color("")) == (None)
    matrix = [[2, 2, 1, 1], [2, 2, 1, 1], [2, 2, 2, 2], [3, 2, 2, 2]]
    assert (is_uniform_square(matrix, 0, 0, 2)) == (True)
    assert (is_uniform_square(matrix, 0, 2, 2)) == (True)
    assert (is_uniform_square(matrix, 1, 1, 3)) == (False)
    assert (is_uniform_square(matrix, 1, 0, 2)) == (True)
    assert (is_uniform_square(matrix, 2, 2, 2)) == (True)
    assert (is_uniform_square(matrix, 3, 3, 2)) == (False)
    assert (is_uniform_square(matrix, -1, 0, 1)) == (False)
    assert (is_uniform_square(matrix, 0, 0, 0)) == (False)
    assert (largest_uniform_square([[2, 2, 1, 1], [2, 2, 1, 1], [2, 2, 2, 2], [3, 2, 2, 2]])) == ((0, 0, 2))
    assert (largest_uniform_square([[7, 7], [7, 7]])) == ((0, 0, 2))
    assert (largest_uniform_square([[1, 2], [3, 4]])) == ((0, 0, 1))
    assert (largest_uniform_square([[-1, -1, -1]])) == ((0, 0, 1))
    assert (largest_uniform_square([[], []])) == ((-1, -1, 0))
    assert (largest_uniform_square([])) == ((-1, -1, 0))
    cards = [ {"id": 11, "owner": 1, "balance": 30}, {"id": 12, "owner": 2, "balance": 20}, {"id": 13, "owner": 1, "balance": 50}, {"id": 14, "owner": 1, "balance": 0}, {"id": 15, "owner": 3, "balance": 12} ]
    purchases = [ {"id": 101, "customer": 1, "amount": 45}, {"id": 102, "customer": 2, "amount": 25}, {"id": 103, "customer": 1, "amount": 36}, {"id": 104, "customer": 3, "amount": 12}, {"id": 105, "customer": 1, "amount": 5}, {"id": 106, "customer": 2, "amount": 0} ]
    assert (gift_card_payment_plan(cards, 1, 45)) == ([(11, 30), (13, 15)])
    assert (gift_card_payment_plan(cards, 1, 80)) == ([(11, 30), (13, 50)])
    assert (gift_card_payment_plan(cards, 1, 81)) == (None)
    assert (gift_card_payment_plan(cards, 2, 5)) == ([(12, 5)])
    assert (gift_card_payment_plan(cards, 3, 12)) == ([(15, 12)])
    assert (gift_card_payment_plan(cards, 9, 10)) == (None)
    assert (gift_card_payment_plan(cards, 9, 0)) == ([])
    assert (process_gift_card_payments(cards, purchases)) == (([101, 104, 105, 106], [102, 103]))
    assert ([c["balance"] for c in cards]) == ([0, 20, 30, 0, 0])
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_057.md) | [כל המבחנים](README.md)

</div>
