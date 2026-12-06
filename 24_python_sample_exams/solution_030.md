<div dir="rtl">

# פתרון מבחן דוגמה 030

[חזרה למבחן](exam_030.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

המספר של דרכי העלייה הוא סכום מספר הדרכים להגיע משתי המדרגות הקודמות.

מעבירים ברקורסיה שני ערכים עוקבים, כך שמספר הקריאות ליניארי.

### קוד הפתרון

<div dir="ltr">

```python
def count_staircase_paths(n):
    def advance(remaining, current, following):
        if remaining == 0:
            return current
        return advance(remaining - 1, following, current + following)

    return advance(n, 1, 1)
```

</div>

---

## שאלה 2: מחרוזות וספירת מילים

### דרך הפתרון

ממירים לאותיות קטנות ומזהים רצפים של תווים אלפאנומריים.

צוברים את השכיחויות במילון ומחזירים את המילים בעלות השכיחות המרבית לפי סדר ההופעה הראשון.

### קוד הפתרון

<div dir="ltr">

```python
def most_frequent_words(text):
    counts = {}
    word = ""
    for char in text.lower() + " ":
        if char.isalnum():
            word += char
        elif word:
            counts[word] = counts.get(word, 0) + 1
            word = ""
    highest = max(counts.values(), default=0)
    return [word for word in counts if counts[word] == highest], highest
```

</div>

---

## שאלה 3: מטריצות וסכומי אלכסונים

### דרך הפתרון

באלכסון עולה סכום האינדקסים קבוע.

לכל שורה מחשבים ישירות את העמודה המתאימה ובודקים את גבולותיה.

לאחר מכן משווים את סכומי כל האלכסונים החוקיים.

### קוד הפתרון

<div dir="ltr">

```python
def rising_diagonal_sum(matrix, diagonal_id):
    total = 0
    if not matrix or not matrix[0]:
        return total
    cols = len(matrix[0])
    start = max(0, diagonal_id - cols + 1)
    end = min(len(matrix) - 1, diagonal_id)
    for r in range(start, end + 1):
        total += matrix[r][diagonal_id - r]
    return total


def strongest_rising_diagonals(matrix):
    if not matrix or not matrix[0]:
        return [], 0
    best = None
    result = []
    for i in range(len(matrix) + len(matrix[0]) - 1):
        total = rising_diagonal_sum(matrix, i)
        if best is None or total > best:
            best = total
            result = [i]
        elif total == best:
            result.append(i)
    return result, best
```

</div>

---

## שאלה 4: מבני נתונים ומעקב אחר אספקת הזמנות

### דרך הפתרון

מאחדים את כל כמויות האספקה של ההזמנה לפי מוצר.

לכל פריט נדרש מחשבים כמות חסרה חיובית בלבד.

בדוח לפי לקוחות מאחדים חוסרים של הזמנות שונות ורושמים הזמנות שהושלמו.

### קוד הפתרון

<div dir="ltr">

```python
def missing_order_items(orders, deliveries, order_id):
    order = next((o for o in orders if o["id"] == order_id), None)
    if order is None:
        return None
    received = {}
    for delivery in deliveries:
        if delivery["order_id"] == order_id:
            i = delivery["product_id"]
            received[i] = received.get(i, 0) + delivery["quantity"]
    result = []
    for i, quantity in order["items"]:
        missing = quantity - received.get(i, 0)
        if missing > 0:
            result.append((i, missing))
    return result


def customer_delivery_report(orders, deliveries):
    result = {}
    for order in orders:
        complete, missing = result.setdefault(order["customer"], ([], {}))
        items = missing_order_items(orders, deliveries, order["id"])
        if not items:
            complete.append(order["id"])
        else:
            for i, quantity in items:
                missing[i] = missing.get(i, 0) + quantity
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (count_staircase_paths(0)) == (1), "count_staircase_paths example 1"
    assert (count_staircase_paths(1)) == (1), "count_staircase_paths example 2"
    assert (count_staircase_paths(2)) == (2), "count_staircase_paths example 3"
    assert (count_staircase_paths(3)) == (3), "count_staircase_paths example 4"
    assert (count_staircase_paths(4)) == (5), "count_staircase_paths example 5"
    assert (count_staircase_paths(6)) == (13), "count_staircase_paths example 6"
    assert (most_frequent_words("Python, SQL! python; SQL. Data")) == ((["python", "sql"], 2)), "most_frequent_words example 7"
    assert (most_frequent_words("go-go GO stop")) == ((["go"], 3)), "most_frequent_words example 8"
    assert (most_frequent_words("a1 A1 a2")) == ((["a1"], 2)), "most_frequent_words example 9"
    assert (most_frequent_words("one two three")) == ((["one", "two", "three"], 1)), "most_frequent_words example 10"
    assert (most_frequent_words("___ ! ...")) == (([], 0)), "most_frequent_words example 11"
    assert (most_frequent_words("")) == (([], 0)), "most_frequent_words example 12"
    matrix = [ [2, -1, 4, 3], [5,  6, 1, 2], [0,  7, 8, 9] ]
    assert (rising_diagonal_sum(matrix, 0)) == (2), "rising_diagonal_sum example 13"
    assert (rising_diagonal_sum(matrix, 1)) == (4), "rising_diagonal_sum example 14"
    assert (rising_diagonal_sum(matrix, 2)) == (10), "rising_diagonal_sum example 15"
    assert (rising_diagonal_sum(matrix, 3)) == (11), "rising_diagonal_sum example 16"
    assert (rising_diagonal_sum(matrix, 4)) == (10), "rising_diagonal_sum example 17"
    assert (rising_diagonal_sum(matrix, 5)) == (9), "rising_diagonal_sum example 18"
    assert (rising_diagonal_sum(matrix, 6)) == (0), "rising_diagonal_sum example 19"
    assert (rising_diagonal_sum(matrix, -1)) == (0), "rising_diagonal_sum example 20"
    assert (rising_diagonal_sum([], 0)) == (0), "rising_diagonal_sum example 21"
    assert (strongest_rising_diagonals(matrix)) == (([3], 11)), "strongest_rising_diagonals example 22"
    assert (strongest_rising_diagonals([[2, 1], [1, 2]])) == (([0, 1, 2], 2)), "strongest_rising_diagonals example 23"
    assert (strongest_rising_diagonals([[-5, -1], [-2, -4]])) == (([1], -3)), "strongest_rising_diagonals example 24"
    assert (strongest_rising_diagonals([[0, 0, 0]])) == (([0, 1, 2], 0)), "strongest_rising_diagonals example 25"
    assert (strongest_rising_diagonals([[], []])) == (([], 0)), "strongest_rising_diagonals example 26"
    assert (strongest_rising_diagonals([])) == (([], 0)), "strongest_rising_diagonals example 27"
    orders = [ {"id": 101, "customer": "Dana", "items": [(1, 5), (2, 3)]}, {"id": 102, "customer": "Avi", "items": [(2, 4), (3, 2)]}, {"id": 103, "customer": "Dana", "items": [(1, 2)]}, {"id": 104, "customer": "Noa", "items": [(3, 1)]} ]
    deliveries = [ {"order_id": 101, "product_id": 1, "quantity": 2}, {"order_id": 101, "product_id": 1, "quantity": 4}, {"order_id": 101, "product_id": 2, "quantity": 1}, {"order_id": 102, "product_id": 2, "quantity": 4}, {"order_id": 102, "product_id": 3, "quantity": 2}, {"order_id": 103, "product_id": 2, "quantity": 7}, {"order_id": 104, "product_id": 3, "quantity": 3} ]
    assert (missing_order_items(orders, deliveries, 101)) == ([(2, 2)]), "missing_order_items example 28"
    assert (missing_order_items(orders, deliveries, 102)) == ([]), "missing_order_items example 29"
    assert (missing_order_items(orders, deliveries, 103)) == ([(1, 2)]), "missing_order_items example 30"
    assert (missing_order_items(orders, deliveries, 104)) == ([]), "missing_order_items example 31"
    assert (missing_order_items(orders, deliveries, 999)) == (None), "missing_order_items example 32"
    assert (missing_order_items(orders, [], 101)) == ([(1, 5), (2, 3)]), "missing_order_items example 33"
    assert (customer_delivery_report(orders, deliveries)) == ({ "Dana": ([], {2: 2, 1: 2}), "Avi": ([102], {}), "Noa": ([104], {}) }), "customer_delivery_report example 34"
    assert (customer_delivery_report(orders, [])) == ({ "Dana": ([], {1: 7, 2: 3}), "Avi": ([], {2: 4, 3: 2}), "Noa": ([], {3: 1}) }), "customer_delivery_report example 35"
    assert (customer_delivery_report([], [])) == ({}), "customer_delivery_report example 36"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_030.md) | [כל המבחנים](README.md)

</div>
