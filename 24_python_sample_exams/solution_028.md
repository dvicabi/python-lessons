<div dir="rtl">

# פתרון מבחן דוגמה 028

[חזרה למבחן](exam_028.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בכל קריאה משווים את ספרת היחידות לספרה שלפניה.

אם הסדר אינו עולה מחזירים False, אחרת ממשיכים לבדוק את יתר הספרות.

### קוד הפתרון

<div dir="ltr">

```python
def has_increasing_digits(num):
    if num < 10:
        return True
    return (num // 10) % 10 < num % 10 and has_increasing_digits(num // 10)
```

</div>

---

## שאלה 2: מחרוזות וקידומת משותפת

### דרך הפתרון

מתחילים במחרוזת הראשונה ומקצרים את הקידומת כאשר מילה נוספת אינה מתחילה בה.

אפשר להפסיק כאשר הקידומת התרוקנה.

### קוד הפתרון

<div dir="ltr">

```python
def longest_common_prefix(names):
    if not names:
        return ""
    prefix = names[0]
    for name in names:
        while not name.startswith(prefix):
            prefix = prefix[:-1]
        if not prefix:
            return ""
    return prefix
```

</div>

---

## שאלה 3: מטריצות ועדכון מצב בו זמני

### דרך הפתרון

סופרים את ארבעת השכנים החוקיים בלבד.

בונים מטריצה חדשה ומחשבים את מצבה רק לפי המטריצה המקורית, כדי שכל השינויים יתבצעו בו זמנית.

### קוד הפתרון

<div dir="ltr">

```python
def wet_neighbor_count(garden, row, col):
    total = 0
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < len(garden) and 0 <= c < len(garden[r]):
            total += garden[r][c]
    return total


def irrigation_cycle(garden):
    result = []
    changed = 0
    for r in range(len(garden)):
        row = []
        for c in range(len(garden[r])):
            value = garden[r][c]
            if value == 0 and wet_neighbor_count(garden, r, c) >= 2:
                value = 1
                changed += 1
            row.append(value)
        result.append(row)
    return result, changed
```

</div>

---

## שאלה 4: מבני נתונים ומעקב אחר אחריות למוצרים

### דרך הפתרון

מאתרים את הרכישה ואת משך האחריות של המוצר.

מחשבים את ההפרש בין יום סיום האחריות ליום הנבדק ומונעים תוצאה שלילית לאחר תום האחריות.

בדוח כוללים רק אחריות שעדיין בתוקף ונמצאת בחלון הימים המבוקש.

### קוד הפתרון

<div dir="ltr">

```python
def warranty_days_left(products, purchases, purchase_id, today):
    purchase = next((p for p in purchases if p["id"] == purchase_id), None)
    if purchase is None or today < purchase["day"]:
        return -1
    product = next(p for p in products if p["id"] == purchase["product_id"])
    return max(0, purchase["day"] + product["warranty_days"] - today)


def expiring_warranties(products, purchases, today, max_days):
    result = {}
    for purchase in purchases:
        i = purchase["id"]
        days = warranty_days_left(products, purchases, i, today)
        if 0 < days <= max_days:
            result.setdefault(purchase["customer"], []).append(i)
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (has_increasing_digits(13589)) == (True), "has_increasing_digits example 1"
    assert (has_increasing_digits(1225)) == (False), "has_increasing_digits example 2"
    assert (has_increasing_digits(987)) == (False), "has_increasing_digits example 3"
    assert (has_increasing_digits(102)) == (False), "has_increasing_digits example 4"
    assert (has_increasing_digits(7)) == (True), "has_increasing_digits example 5"
    assert (has_increasing_digits(0)) == (True), "has_increasing_digits example 6"
    assert (longest_common_prefix(["report_01", "report_02", "report_final"])) == ("report_"), "longest_common_prefix example 7"
    assert (longest_common_prefix(["flower", "flow", "flight"])) == ("fl"), "longest_common_prefix example 8"
    assert (longest_common_prefix(["Alpha", "alpha"])) == (""), "longest_common_prefix example 9"
    assert (longest_common_prefix(["test", "testing", "tester"])) == ("test"), "longest_common_prefix example 10"
    assert (longest_common_prefix(["abc", ""])) == (""), "longest_common_prefix example 11"
    assert (longest_common_prefix(["file"])) == ("file"), "longest_common_prefix example 12"
    assert (longest_common_prefix([])) == (""), "longest_common_prefix example 13"
    garden = [ [1, 0, 1], [0, 0, 0], [1, 0, 0] ]
    assert (wet_neighbor_count(garden, 0, 1)) == (2), "wet_neighbor_count example 14"
    assert (wet_neighbor_count(garden, 1, 0)) == (2), "wet_neighbor_count example 15"
    assert (wet_neighbor_count(garden, 1, 1)) == (0), "wet_neighbor_count example 16"
    assert (wet_neighbor_count(garden, 2, 2)) == (0), "wet_neighbor_count example 17"
    assert (wet_neighbor_count([[1]], 0, 0)) == (0), "wet_neighbor_count example 18"
    assert (irrigation_cycle(garden)) == (( [ [1, 1, 1], [1, 0, 0], [1, 0, 0] ], 2 )), "irrigation_cycle example 19"
    assert (irrigation_cycle([[1, 0, 1, 0]])) == (([[1, 1, 1, 0]], 1)), "irrigation_cycle example 20"
    assert (irrigation_cycle([[0]])) == (([[0]], 0)), "irrigation_cycle example 21"
    assert (irrigation_cycle([[], []])) == (([[], []], 0)), "irrigation_cycle example 22"
    assert (irrigation_cycle([])) == (([], 0)), "irrigation_cycle example 23"
    products = [ {"id": 1, "name": "Keyboard", "warranty_days": 30}, {"id": 2, "name": "Screen", "warranty_days": 90}, {"id": 3, "name": "Mouse", "warranty_days": 20} ]
    purchases = [ {"id": 101, "product_id": 1, "customer": "Dana", "day": 10}, {"id": 102, "product_id": 2, "customer": "Avi", "day": 5}, {"id": 103, "product_id": 3, "customer": "Dana", "day": 25}, {"id": 104, "product_id": 1, "customer": "Noa", "day": 50}, {"id": 105, "product_id": 3, "customer": "Avi", "day": 20} ]
    assert (warranty_days_left(products, purchases, 101, 35)) == (5), "warranty_days_left example 24"
    assert (warranty_days_left(products, purchases, 102, 35)) == (60), "warranty_days_left example 25"
    assert (warranty_days_left(products, purchases, 103, 35)) == (10), "warranty_days_left example 26"
    assert (warranty_days_left(products, purchases, 104, 35)) == (-1), "warranty_days_left example 27"
    assert (warranty_days_left(products, purchases, 105, 40)) == (0), "warranty_days_left example 28"
    assert (warranty_days_left(products, purchases, 999, 35)) == (-1), "warranty_days_left example 29"
    assert (expiring_warranties(products, purchases, 35, 10)) == ({"Dana": [101, 103], "Avi": [105]}), "expiring_warranties example 30"
    assert (expiring_warranties(products, purchases, 35, 5)) == ({"Dana": [101], "Avi": [105]}), "expiring_warranties example 31"
    assert (expiring_warranties(products, purchases, 95, 10)) == ({}), "expiring_warranties example 32"
    assert (expiring_warranties(products, [], 35, 10)) == ({}), "expiring_warranties example 33"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_028.md) | [כל המבחנים](README.md)

</div>
