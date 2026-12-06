<div dir="rtl">

# פתרון מבחן דוגמה 050

[חזרה למבחן](exam_050.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה והחלפת ספרות

### דרך הפתרון

מטפלים במקרה של ספרה אחת בנפרד, כולל המספר אפס.

עבור מספר ארוך יותר מחשבים רקורסיבית את החלק השמאלי ומצרפים את ספרת היחידות לאחר ההחלפה, אם נדרשת.

### קוד הפתרון

<div dir="ltr">

```python
def replace_number_digit(num, old_digit, new_digit):
    digit = num % 10
    digit = new_digit if digit == old_digit else digit
    if num < 10:
        return digit
    return replace_number_digit(num // 10, old_digit, new_digit) * 10 + digit
```

</div>

---

## שאלה 2: מחרוזות ופיצול שמות מזהים

### דרך הפתרון

סורקים את המזהה ובודקים בכל אות גדולה את התו הקודם ואת התו הבא.

מוסיפים גבול מילה כאשר האות גדולה אחרי אות קטנה או ספרה, או כאשר היא מתחילה מילה אחרי רצף אותיות גדולות.

ממירים כל חלק לאותיות קטנות.

### קוד הפתרון

<div dir="ltr">

```python
def split_identifier_words(text):
    if not text:
        return []
    result = []
    start = 0
    for i in range(1, len(text)):
        char = text[i]
        previous = text[i - 1]
        following = text[i + 1] if i + 1 < len(text) else ""
        if char.isupper() and (
                previous.islower() or previous.isdigit()
                or (previous.isupper() and following.islower())):
            result.append(text[start:i].lower())
            start = i
    result.append(text[start:].lower())
    return result
```

</div>

---

## שאלה 3: מטריצות ואיחוד עמודות זהות

### דרך הפתרון

משווים עמודות באמצעות סריקת השורות בלבד.

שומרים את אינדקס המופע הראשון של כל עמודה שונה, ומוסיפים לכל עמודה מקורית את אינדקס העמודה המתאימה במטריצה החדשה.

בונים את התוצאה רק לאחר השלמת המיפוי.

### קוד הפתרון

<div dir="ltr">

```python
def columns_are_equal(matrix, first_col, second_col):
    for row in matrix:
        if row[first_col] != row[second_col]:
            return False
    return True


def compress_duplicate_columns(matrix):
    kept = []
    mapping = []
    width = len(matrix[0]) if matrix else 0
    for c in range(width):
        match = -1
        for i in range(len(kept)):
            if columns_are_equal(matrix, kept[i], c):
                match = i
                break
        if match == -1:
            match = len(kept)
            kept.append(c)
        mapping.append(match)
    return [[row[c] for c in kept] for row in matrix], mapping
```

</div>

---

## שאלה 4: מבני נתונים וניהול עודף במכונה

### דרך הפתרון

מחשבים לכל סוג מטבע את הכמות המרבית שניתן לקחת לפי הסכום שנותר ולפי המלאי.

מתכננים את כל ההחזרה לפני שינוי המלאי.

רק אם הסכום כוסה במלואו מעדכנים את הכמויות וממשיכים לבקשה הבאה.

### קוד הפתרון

<div dir="ltr">

```python
def greedy_change_plan(coins, amount):
    plan = []
    remaining = amount
    for coin in coins:
        value = coin["value"]
        quantity = min(coin["stock"], remaining // value)
        if quantity > 0:
            plan.append((value, quantity))
            remaining -= quantity * value
    if remaining != 0:
        return None
    return plan


def process_change_requests(coins, requests):
    catalog = {coin["value"]: coin for coin in coins}
    result = []
    for amount in requests:
        plan = greedy_change_plan(coins, amount)
        if plan is None:
            result.append(False)
        else:
            for value, quantity in plan:
                catalog[value]["stock"] -= quantity
            result.append(True)
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (replace_number_digit(120202, 2, 7)) == (170707), "replace_number_digit example 1"
    assert (replace_number_digit(9009, 9, 0)) == (0), "replace_number_digit example 2"
    assert (replace_number_digit(105, 0, 8)) == (185), "replace_number_digit example 3"
    assert (replace_number_digit(0, 0, 7)) == (7), "replace_number_digit example 4"
    assert (replace_number_digit(0, 3, 5)) == (0), "replace_number_digit example 5"
    assert (replace_number_digit(555, 5, 0)) == (0), "replace_number_digit example 6"
    assert (replace_number_digit(123, 4, 9)) == (123), "replace_number_digit example 7"
    assert (replace_number_digit(808, 8, 8)) == (808), "replace_number_digit example 8"
    assert (split_identifier_words("getUserName")) == (["get", "user", "name"]), "split_identifier_words example 9"
    assert (split_identifier_words("HTTPServer")) == (["http", "server"]), "split_identifier_words example 10"
    assert (split_identifier_words("parseXMLFile")) == (["parse", "xml", "file"]), "split_identifier_words example 11"
    assert (split_identifier_words("version2Value")) == (["version2", "value"]), "split_identifier_words example 12"
    assert (split_identifier_words("JSON")) == (["json"]), "split_identifier_words example 13"
    assert (split_identifier_words("ABc")) == (["a", "bc"]), "split_identifier_words example 14"
    assert (split_identifier_words("3DModel")) == (["3", "d", "model"]), "split_identifier_words example 15"
    assert (split_identifier_words("")) == ([]), "split_identifier_words example 16"
    assert (split_identifier_words("abc123")) == (["abc123"]), "split_identifier_words example 17"
    matrix = [[1, 7, 1, 3, 7], [2, 8, 2, 4, 8], [0, 9, 0, 5, 9]]
    assert (columns_are_equal(matrix, 0, 2)) == (True), "columns_are_equal example 18"
    assert (columns_are_equal(matrix, 1, 4)) == (True), "columns_are_equal example 19"
    assert (columns_are_equal(matrix, 0, 1)) == (False), "columns_are_equal example 20"
    assert (columns_are_equal(matrix, 3, 3)) == (True), "columns_are_equal example 21"
    assert (columns_are_equal(matrix, 2, 4)) == (False), "columns_are_equal example 22"
    assert (compress_duplicate_columns([[1, 7, 1, 3, 7], [2, 8, 2, 4, 8], [0, 9, 0, 5, 9]])) == (([[1, 7, 3], [2, 8, 4], [0, 9, 5]], [0, 1, 0, 2, 1])), "compress_duplicate_columns example 23"
    assert (compress_duplicate_columns([[1, 1, 1], [2, 2, 2]])) == (([[1], [2]], [0, 0, 0])), "compress_duplicate_columns example 24"
    assert (compress_duplicate_columns([[1, 2, 3]])) == (([[1, 2, 3]], [0, 1, 2])), "compress_duplicate_columns example 25"
    assert (compress_duplicate_columns([[4]])) == (([[4]], [0])), "compress_duplicate_columns example 26"
    assert (compress_duplicate_columns([[], []])) == (([[], []], [])), "compress_duplicate_columns example 27"
    assert (compress_duplicate_columns([])) == (([], [])), "compress_duplicate_columns example 28"
    coins = [ {"value": 10, "stock": 2}, {"value": 5, "stock": 1}, {"value": 2, "stock": 3}, {"value": 1, "stock": 4} ]
    assert (greedy_change_plan(coins, 17)) == ([(10, 1), (5, 1), (2, 1)]), "greedy_change_plan example 29"
    assert (greedy_change_plan(coins, 19)) == ([(10, 1), (5, 1), (2, 2)]), "greedy_change_plan example 30"
    assert (greedy_change_plan(coins, 30)) == ([(10, 2), (5, 1), (2, 2), (1, 1)]), "greedy_change_plan example 31"
    assert (greedy_change_plan(coins, 40)) == (None), "greedy_change_plan example 32"
    assert (greedy_change_plan(coins, 0)) == ([]), "greedy_change_plan example 33"
    assert (greedy_change_plan([{"value": 4, "stock": 1}, {"value": 3, "stock": 2}], 6)) == (None), "greedy_change_plan example 34"
    coins = [ {"value": 10, "stock": 2}, {"value": 5, "stock": 1}, {"value": 2, "stock": 3}, {"value": 1, "stock": 4} ]
    assert (process_change_requests(coins, [17, 19, 3, 0, 2])) == ([True, False, True, True, True]), "process_change_requests example 35"
    assert ([coin["stock"] for coin in coins]) == ([1, 0, 0, 3]), "process_change_requests state example 36"
    coins = [ {"value": 10, "stock": 2}, {"value": 5, "stock": 1}, {"value": 2, "stock": 3}, {"value": 1, "stock": 4} ]
    assert (process_change_requests(coins, [40, 5, 15])) == ([False, True, True]), "process_change_requests example 37"
    assert ([coin["stock"] for coin in coins]) == ([1, 0, 1, 3]), "process_change_requests state example 38"
    coins = [ {"value": 10, "stock": 2}, {"value": 5, "stock": 1}, {"value": 2, "stock": 3}, {"value": 1, "stock": 4} ]
    assert (process_change_requests(coins, [0])) == ([True]), "process_change_requests example 39"
    assert ([coin["stock"] for coin in coins]) == ([2, 1, 3, 4]), "process_change_requests state example 40"
    coins = [ {"value": 10, "stock": 2}, {"value": 5, "stock": 1}, {"value": 2, "stock": 3}, {"value": 1, "stock": 4} ]
    assert (process_change_requests(coins, [])) == ([]), "process_change_requests example 41"
    assert ([coin["stock"] for coin in coins]) == ([2, 1, 3, 4]), "process_change_requests state example 42"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_050.md) | [כל המבחנים](README.md)

</div>
