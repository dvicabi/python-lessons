<div dir="rtl">

# פתרון מבחן דוגמה 016

[חזרה למבחן](exam_016.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

עוברים על האיברים ברמת הקינון הנוכחית.

מספר רגיל מוכפל בעומק הנוכחי, ורשימה פנימית נפתרת בקריאה רקורסיבית עם עומק גדול באחד.

### קוד הפתרון

<div dir="ltr">

```python
def weighted_nested_sum(numbers):
    def calculate(values, depth):
        total = 0
        for value in values:
            if isinstance(value, list):
                total += calculate(value, depth + 1)
            else:
                total += value * depth
        return total
    return calculate(numbers, 1)
```

</div>

---

## שאלה 2: מחרוזות והזזת אותיות

### דרך הפתרון

לכל אות מוצאים את מיקומה ביחס לאות הראשונה באלפבית המתאים.

שארית חלוקה ב־26 מאפשרת הזזה מעגלית גם עבור ערכים שליליים.

יתר התווים נשמרים.

### קוד הפתרון

<div dir="ltr">

```python
def shift_letters(text, amount):
    result = ""
    for char in text:
        if "A" <= char <= "Z":
            base = ord("A")
            result += chr(base + (ord(char) - base + amount) % 26)
        elif "a" <= char <= "z":
            base = ord("a")
            result += chr(base + (ord(char) - base + amount) % 26)
        else:
            result += char
    return result
```

</div>

---

## שאלה 3: רשימות ובחירת תקופת רכישה ומכירה

### דרך הפתרון

לכל יום מכירה מאתרים את יום הרכישה בעל המחיר הנמוך ביותר לפניו.

משווים את הרווחים ומעדכנים רק אם הרווח חיובי וגדול מהרווח הקודם.

### קוד הפתרון

<div dir="ltr">

```python
def cheapest_day_before(prices, sell_day):
    if sell_day == 0:
        return -1
    best = 0
    for i in range(1, sell_day):
        if prices[i] < prices[best]:
            best = i
    return best


def best_trade(prices):
    best = (-1, -1, 0)
    for sell_day in range(1, len(prices)):
        buy_day = cheapest_day_before(prices, sell_day)
        profit = prices[sell_day] - prices[buy_day]
        if profit > best[2]:
            best = (buy_day, sell_day, profit)
    return best
```

</div>

---

## שאלה 4: מבני נתונים וחישוב צריכת חשמל

### דרך הפתרון

סוכמים את כל המדידות בחודש המבוקש עבור המונים של הלקוח.

מחשבים את התשלום המדורג לאחר איחוד הצריכה ולא עבור כל מונה בנפרד.

### קוד הפתרון

<div dir="ltr">

```python
def monthly_usage(customers, readings, customer_id, month):
    customer = next((c for c in customers if c["id"] == customer_id), None)
    if customer is None:
        return -1
    meters = set(customer["meters"])
    return sum(r["usage"] for r in readings
               if r["meter_id"] in meters and r["month"] == month)


def monthly_bills(customers, readings, month):
    result = {}
    for customer in customers:
        i = customer["id"]
        usage = monthly_usage(customers, readings, i, month)
        result[i] = min(usage, 100) + 2 * min(max(usage - 100, 0), 100) + 3 * max(usage - 200, 0)
    return result
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert weighted_nested_sum([2, [3, [4]], 5]) == 25
    assert weighted_nested_sum([[2], [-3, 4]]) == 6
    assert weighted_nested_sum([[], [[5]]]) == 15
    assert weighted_nested_sum([]) == 0
    assert shift_letters("Abc XYZ!", 3) == "Def ABC!"
    assert shift_letters("Az-19", 1) == "Ba-19"
    assert shift_letters("Abc", -2) == "Yza"
    assert shift_letters("Zoo!", 27) == "App!"
    assert shift_letters("", 10) == ""
    prices = [8, 3, 5, 2, 9, 4, 10]
    assert cheapest_day_before(prices, 4) == 3
    assert cheapest_day_before(prices, 0) == -1
    assert cheapest_day_before([4, 4, 9], 2) == 0
    assert best_trade(prices) == (3, 6, 8)
    assert best_trade([2, 6, 2, 6]) == (0, 1, 4)
    assert best_trade([7, 5, 3, 1]) == (-1, -1, 0)
    assert best_trade([]) == (-1, -1, 0)
    customers = [{"id": i, "meters": m} for i, m in [(1, [101, 102]), (2, [103]), (3, [104]), (4, [])]]
    readings = [{"meter_id": i, "month": m, "usage": u} for i, m, u in [(101, 6, 70), (102, 6, 50), (101, 6, 30), (103, 6, 90), (104, 6, 200), (101, 7, 250), (103, 7, 40)]]
    assert monthly_usage(customers, readings, 1, 6) == 150
    assert monthly_usage(customers, readings, 1, 7) == 250
    assert monthly_usage(customers, readings, 4, 6) == 0
    assert monthly_usage(customers, readings, 9, 6) == -1
    assert monthly_bills(customers, readings, 6) == {1: 200, 2: 90, 3: 300, 4: 0}
    assert monthly_bills(customers, readings, 7) == {1: 450, 2: 40, 3: 0, 4: 0}
    assert monthly_bills(customers, [], 6) == {1: 0, 2: 0, 3: 0, 4: 0}
    assert monthly_bills([], [], 6) == {}
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_016.md) | [כל המבחנים](README.md)

</div>
