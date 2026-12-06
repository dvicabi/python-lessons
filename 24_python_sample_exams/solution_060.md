<div dir="rtl">

# פתרון מבחן דוגמה 060

[חזרה למבחן](exam_060.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וספירת בחירות

### דרך הפתרון

מספר הצירופים הוא סכום מספר הבחירות הכוללות את הפריט הראשון ומספר הבחירות שאינן כוללות אותו.

מטפלים תחילה בבחירה בלתי אפשרית ובמקרי העצירה של בחירה ריקה או בחירת כל הפריטים.

### קוד הפתרון

<div dir="ltr">

```python
def count_combinations(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return count_combinations(n - 1, k - 1) + count_combinations(n - 1, k)
```

</div>

---

## שאלה 2: מחרוזות והדגשת התאמות חופפות

### דרך הפתרון

מסמנים את כל התווים המכוסים על ידי כל מופע של המחרוזת, כולל מופעים חופפים.

בסריקה נוספת מוסיפים סוגר פותח במעבר מתו רגיל למודגש וסוגר סוגר במעבר ההפוך.

### קוד הפתרון

<div dir="ltr">

```python
def highlight_overlapping_matches(text, word):
    if not word:
        return text
    marked = [False] * len(text)
    for i in range(len(text) - len(word) + 1):
        if text.startswith(word, i):
            for j in range(i, i + len(word)):
                marked[j] = True
    result = []
    for i, char in enumerate(text):
        if marked[i] and (i == 0 or not marked[i - 1]):
            result.append("[")
        result.append(char)
        if marked[i] and (i == len(text) - 1 or not marked[i + 1]):
            result.append("]")
    return "".join(result)
```

</div>

---

## שאלה 3: רשימות והסרת מקטע לצורך מיון

### דרך הפתרון

סורקים את הרשימה ומדלגים על האינדקסים במקטע המיועד להסרה.

שומרים את הערך האחרון שנבדק כדי להשוות גם בין שני צדדי המקטע.

בודקים אורכים בסדר עולה ובכל אורך את כל ההתחלות, ולכן ההתאמה הראשונה היא הפתרון הנדרש.

### קוד הפתרון

<div dir="ltr">

```python
def is_sorted_without_block(numbers, start, length):
    previous = None
    for i in range(len(numbers)):
        if not start <= i < start + length:
            if previous is not None and numbers[i] < previous:
                return False
            previous = numbers[i]
    return True


def shortest_removal_for_sorted(numbers):
    for length in range(len(numbers) + 1):
        for start in range(len(numbers) - length + 1):
            if is_sorted_without_block(numbers, start, length):
                return start, length
```

</div>

---

## שאלה 4: מבני נתונים ואיחוד רשומות לקוחות

### דרך הפתרון

מנרמלים את כתובות הדואר האלקטרוני ומאתרים את הרשומה הראשונה בעלת הכתובת המתאימה.

מאתחלים סכום אפס לכל מזהה קובע ואז מעבירים כל הזמנה למזהה הקובע שלה.

הזמנות לא מזוהות נשמרות בנפרד.

### קוד הפתרון

<div dir="ltr">

```python
def canonical_customer_id(customers, customer_id):
    customer = next((c for c in customers if c["id"] == customer_id), None)
    if customer is None:
        return -1
    email = customer["email"].strip().lower()
    for record in customers:
        if record["email"].strip().lower() == email:
            return record["id"]


def consolidated_order_totals(customers, orders):
    mapping = {c["id"]: canonical_customer_id(customers, c["id"]) for c in customers}
    totals = {i: 0 for i in mapping.values()}
    unknown = []
    for order in orders:
        i = mapping.get(order["customer_id"], -1)
        if i == -1:
            unknown.append(order["id"])
        else:
            totals[i] += order["amount"]
    return totals, unknown
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (count_combinations(4, 2)) == (6)
    assert (count_combinations(5, 3)) == (10)
    assert (count_combinations(6, 1)) == (6)
    assert (count_combinations(7, 7)) == (1)
    assert (count_combinations(4, 5)) == (0)
    assert (count_combinations(0, 0)) == (1)
    assert (count_combinations(0, 2)) == (0)
    assert (count_combinations(10, 0)) == (1)
    assert (highlight_overlapping_matches("banana", "ana")) == ("b[anana]")
    assert (highlight_overlapping_matches("aaaa", "aa")) == ("[aaaa]")
    assert (highlight_overlapping_matches("ababcab", "ab")) == ("[abab]c[ab]")
    assert (highlight_overlapping_matches("test TEST test", "test")) == ("[test] TEST [test]")
    assert (highlight_overlapping_matches("abc", "abcd")) == ("abc")
    assert (highlight_overlapping_matches("abc", "")) == ("abc")
    assert (highlight_overlapping_matches("", "x")) == ("")
    assert (highlight_overlapping_matches("x.x.x", ".x")) == ("x[.x.x]")
    numbers = [1, 3, 8, 2, 4, 6]
    assert (is_sorted_without_block([1, 3, 8, 2, 4, 6], 1, 2)) == (True)
    assert (is_sorted_without_block([1, 3, 8, 2, 4, 6], 2, 1)) == (False)
    assert (is_sorted_without_block([1, 3, 8, 2, 4, 6], 2, 2)) == (True)
    assert (is_sorted_without_block([1, 2, 2], 0, 0)) == (True)
    assert (is_sorted_without_block([3, 1, 2], 0, 1)) == (True)
    assert (is_sorted_without_block([], 0, 0)) == (True)
    assert (shortest_removal_for_sorted([1, 3, 8, 2, 4, 6])) == ((1, 2))
    assert (shortest_removal_for_sorted([3, 1, 2])) == ((0, 1))
    assert (shortest_removal_for_sorted([1, 2, 2, 3])) == ((0, 0))
    assert (shortest_removal_for_sorted([4, 3, 2, 1])) == ((0, 3))
    assert (shortest_removal_for_sorted([1, 5, 2, 3, 4])) == ((1, 1))
    assert (shortest_removal_for_sorted([7])) == ((0, 0))
    assert (shortest_removal_for_sorted([])) == ((0, 0))
    customers = [ {"id": 11, "email": "Dana@example.test"}, {"id": 12, "email": "avi@example.test"}, {"id": 13, "email": "dana@EXAMPLE.test"}, {"id": 14, "email": "Noa@example.test"}, {"id": 15, "email": " AVI@example.test "}, {"id": 16, "email": "eli@example.test"} ]
    orders = [ {"id": 101, "customer_id": 13, "amount": 50}, {"id": 102, "customer_id": 12, "amount": 20}, {"id": 103, "customer_id": 15, "amount": 35}, {"id": 104, "customer_id": 11, "amount": 10}, {"id": 105, "customer_id": 14, "amount": 40}, {"id": 106, "customer_id": 999, "amount": 25} ]
    assert (canonical_customer_id(customers, 11)) == (11)
    assert (canonical_customer_id(customers, 12)) == (12)
    assert (canonical_customer_id(customers, 13)) == (11)
    assert (canonical_customer_id(customers, 14)) == (14)
    assert (canonical_customer_id(customers, 15)) == (12)
    assert (canonical_customer_id(customers, 16)) == (16)
    assert (canonical_customer_id(customers, 999)) == (-1)
    assert (consolidated_order_totals(customers, orders)) == (({11: 60, 12: 55, 14: 40, 16: 0}, [106]))
    assert (consolidated_order_totals(customers, [])) == (({11: 0, 12: 0, 14: 0, 16: 0}, []))
    assert (consolidated_order_totals([], orders)) == (({}, [101, 102, 103, 104, 105, 106]))
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_060.md) | [כל המבחנים](README.md)

</div>
