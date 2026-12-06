<div dir="rtl">

# פתרון מבחן דוגמה 052

[חזרה למבחן](exam_052.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה ובדיקת סדרה חשבונית

### דרך הפתרון

מחשבים את ההפרש הראשון פעם אחת.

בודקים רקורסיבית כל זוג סמוך נוסף מול אותו הפרש.

רשימה הקצרה משלושה איברים עומדת בתנאי תמיד.

### קוד הפתרון

<div dir="ltr">

```python
def is_arithmetic_progression(numbers):
    if len(numbers) < 3:
        return True
    difference = numbers[1] - numbers[0]

    def scan(i):
        if i == len(numbers):
            return True
        return numbers[i] - numbers[i - 1] == difference and scan(i + 1)

    return scan(2)
```

</div>

---

## שאלה 2: מחרוזות ופענוח הקלדה מספרית

### דרך הפתרון

מפרידים את קבוצות הספרות ומוודאים שכל קבוצה מורכבת מאותה ספרה ושמספר ההופעות חוקי לפי המיפוי.

בוחרים את האות לפי אורך הקבוצה פחות אחת.

### קוד הפתרון

<div dir="ltr">

```python
def decode_keypad_message(text):
    keys = {"2": "ABC", "3": "DEF", "4": "GHI", "5": "JKL",
            "6": "MNO", "7": "PQRS", "8": "TUV", "9": "WXYZ", "0": " "}
    result = []
    for group in text.split():
        key = group[0]
        if key not in keys or len(group) > len(keys[key]):
            return None
        if any(char != key for char in group):
            return None
        result.append(keys[key][len(group) - 1])
    return "".join(result)
```

</div>

---

## שאלה 3: רשימות ומיזוג מספר רשימות ממוינות

### דרך הפתרון

שומרים אינדקס קריאה נפרד לכל רשימה פנימית.

בכל שלב בוחרים את הרשימה בעלת הערך הזמין הקטן ביותר ומקדמים רק את האינדקס שלה.

מאחר שכל רשימה ממוינת, התוצאה נבנית בסדר עולה ללא מיון מחדש.

### קוד הפתרון

<div dir="ltr">

```python
def smallest_current_row(rows, positions):
    best = -1
    for i in range(len(rows)):
        if positions[i] < len(rows[i]):
            if best == -1 or rows[i][positions[i]] < rows[best][positions[best]]:
                best = i
    return best


def merge_sorted_rows(rows):
    positions = [0] * len(rows)
    values = []
    sources = []
    i = smallest_current_row(rows, positions)
    while i != -1:
        values.append(rows[i][positions[i]])
        sources.append(i)
        positions[i] += 1
        i = smallest_current_row(rows, positions)
    return values, sources
```

</div>

---

## שאלה 4: מבני נתונים ומחירי מוצרים היסטוריים

### דרך הפתרון

מאתרים את רשומת המחיר בעלת היום המאוחר ביותר שאינו אחרי יום העסקה.

בתמחור העסקה מצטברים מחירי כל הפריטים לפי הכמויות.

אם מוצר אחד אינו ניתן לתמחור, לא שומרים מחיר חלקי לעסקה.

### קוד הפתרון

<div dir="ltr">

```python
def product_price_on_day(products, prices, product_id, day):
    if not any(p["id"] == product_id for p in products):
        return None
    latest = None
    for price in prices:
        if price["product_id"] == product_id and price["day"] <= day:
            if latest is None or price["day"] > latest["day"]:
                latest = price
    return None if latest is None else latest["price"]


def historical_sales_report(products, prices, sales):
    totals = {}
    rejected = []
    for sale in sales:
        total = 0
        valid = True
        for product, quantity in sale["items"]:
            price = product_price_on_day(products, prices, product, sale["day"])
            if price is None:
                valid = False
                break
            total += price * quantity
        if valid:
            totals[sale["id"]] = total
        else:
            rejected.append(sale["id"])
    return totals, rejected
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (is_arithmetic_progression([2, 5, 8, 11])) == (True), "is_arithmetic_progression example 1"
    assert (is_arithmetic_progression([9, 6, 3, 0, -3])) == (True), "is_arithmetic_progression example 2"
    assert (is_arithmetic_progression([4, 4, 4])) == (True), "is_arithmetic_progression example 3"
    assert (is_arithmetic_progression([1, 3, 6])) == (False), "is_arithmetic_progression example 4"
    assert (is_arithmetic_progression([1, 2, 3, 5])) == (False), "is_arithmetic_progression example 5"
    assert (is_arithmetic_progression([4, 8])) == (True), "is_arithmetic_progression example 6"
    assert (is_arithmetic_progression([7])) == (True), "is_arithmetic_progression example 7"
    assert (is_arithmetic_progression([])) == (True), "is_arithmetic_progression example 8"
    keys = {"2": "ABC", "3": "DEF", "4": "GHI", "5": "JKL", "6": "MNO", "7": "PQRS", "8": "TUV", "9": "WXYZ", "0": " "}
    assert (decode_keypad_message("44 33 555 555 666")) == ("HELLO"), "decode_keypad_message example 9"
    assert (decode_keypad_message("2 22 222 0 9999")) == ("ABC Z"), "decode_keypad_message example 10"
    assert (decode_keypad_message("  7777   33  ")) == ("SE"), "decode_keypad_message example 11"
    assert (decode_keypad_message("0 0")) == ("  "), "decode_keypad_message example 12"
    assert (decode_keypad_message("22 23")) == (None), "decode_keypad_message example 13"
    assert (decode_keypad_message("2222")) == (None), "decode_keypad_message example 14"
    assert (decode_keypad_message("1")) == (None), "decode_keypad_message example 15"
    assert (decode_keypad_message("00")) == (None), "decode_keypad_message example 16"
    assert (decode_keypad_message("a")) == (None), "decode_keypad_message example 17"
    assert (decode_keypad_message("")) == (""), "decode_keypad_message example 18"
    rows = [[1, 4, 4, 9], [], [-2, 3, 8], [1, 1, 7]]
    assert (smallest_current_row(rows, [0, 0, 0, 0])) == (2), "smallest_current_row example 19"
    assert (smallest_current_row(rows, [0, 0, 1, 0])) == (0), "smallest_current_row example 20"
    assert (smallest_current_row(rows, [1, 0, 1, 1])) == (3), "smallest_current_row example 21"
    assert (smallest_current_row(rows, [4, 0, 3, 2])) == (3), "smallest_current_row example 22"
    assert (smallest_current_row(rows, [4, 0, 3, 3])) == (-1), "smallest_current_row example 23"
    assert (smallest_current_row([], [])) == (-1), "smallest_current_row example 24"
    assert (merge_sorted_rows([[1, 4, 4, 9], [], [-2, 3, 8], [1, 1, 7]])) == (([-2, 1, 1, 1, 3, 4, 4, 7, 8, 9], [2, 0, 3, 3, 2, 0, 0, 3, 2, 0])), "merge_sorted_rows example 25"
    assert (merge_sorted_rows([[2, 2], [2], [1, 3]])) == (([1, 2, 2, 2, 3], [2, 0, 0, 1, 2])), "merge_sorted_rows example 26"
    assert (merge_sorted_rows([[], [-3], []])) == (([-3], [1])), "merge_sorted_rows example 27"
    assert (merge_sorted_rows([[1, 3, 5]])) == (([1, 3, 5], [0, 0, 0])), "merge_sorted_rows example 28"
    assert (merge_sorted_rows([[], []])) == (([], [])), "merge_sorted_rows example 29"
    assert (merge_sorted_rows([])) == (([], [])), "merge_sorted_rows example 30"
    products = [ {"id": 1, "name": "Pen"}, {"id": 2, "name": "Notebook"}, {"id": 3, "name": "Bag"}, {"id": 4, "name": "Ruler"} ]
    prices = [ {"product_id": 1, "day": 5, "price": 4}, {"product_id": 1, "day": 1, "price": 3}, {"product_id": 2, "day": 3, "price": 12}, {"product_id": 1, "day": 10, "price": 5}, {"product_id": 2, "day": 8, "price": 15}, {"product_id": 3, "day": 6, "price": 40} ]
    sales = [ {"id": 101, "day": 2, "items": [[1, 2]]}, {"id": 102, "day": 5, "items": [[1, 3], [2, 1]]}, {"id": 103, "day": 4, "items": [[1, 1], [3, 1]]}, {"id": 104, "day": 10, "items": [[2, 2], [3, 1], [1, 1]]}, {"id": 105, "day": 7, "items": []}, {"id": 106, "day": 12, "items": [[4, 2]]} ]
    assert (product_price_on_day(products, prices, 1, 2)) == (3), "product_price_on_day example 31"
    assert (product_price_on_day(products, prices, 1, 5)) == (4), "product_price_on_day example 32"
    assert (product_price_on_day(products, prices, 1, 10)) == (5), "product_price_on_day example 33"
    assert (product_price_on_day(products, prices, 2, 7)) == (12), "product_price_on_day example 34"
    assert (product_price_on_day(products, prices, 3, 4)) == (None), "product_price_on_day example 35"
    assert (product_price_on_day(products, prices, 4, 12)) == (None), "product_price_on_day example 36"
    assert (product_price_on_day(products, prices, 9, 12)) == (None), "product_price_on_day example 37"
    assert (historical_sales_report(products, prices, sales)) == (({101: 6, 102: 24, 104: 75, 105: 0}, [103, 106])), "historical_sales_report example 38"
    assert (historical_sales_report(products, [], sales)) == (({105: 0}, [101, 102, 103, 104, 106])), "historical_sales_report example 39"
    assert (historical_sales_report(products, prices, [])) == (({}, [])), "historical_sales_report example 40"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_052.md) | [כל המבחנים](README.md)

</div>
