<div dir="rtl">

# פתרון מבחן דוגמה 049

[חזרה למבחן](exam_049.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה וקבוצות ספרות

### דרך הפתרון

שארית החלוקה ב־100 מחלצת את קבוצת הספרות הימנית.

מוסיפים אותה לסכום המתקבל מהמשך המספר לאחר חלוקה שלמה ב־100.

### קוד הפתרון

<div dir="ltr">

```python
def sum_two_digit_groups(num):
    if num < 100:
        return num
    return num % 100 + sum_two_digit_groups(num // 100)
```

</div>

---

## שאלה 2: מחרוזות וזוגות מילים חוזרים

### דרך הפתרון

מפצלים את הטקסט למילים באותיות קטנות.

מונים זוגות סמוכים במילון לפי סדר המופע הראשון ומחזירים רק זוגות שנספרו לפחות פעמיים.

### קוד הפתרון

<div dir="ltr">

```python
def repeated_word_pairs(text):
    words = text.lower().split()
    counts = {}
    for i in range(len(words) - 1):
        pair = (words[i], words[i + 1])
        counts[pair] = counts.get(pair, 0) + 1
    return [(a, b, count) for (a, b), count in counts.items() if count >= 2]
```

</div>

---

## שאלה 3: מטריצות ודחיסת בלוקים

### דרך הפתרון

מגבילים את גבולות הבלוק לממדי המטריצה ומעדכנים את המינימום והמקסימום במהלך הסריקה.

בונים מטריצת תוצאות חדשה על ידי התקדמות לפי גובה ורוחב הבלוק, כולל בלוקים חלקיים בקצוות.

### קוד הפתרון

<div dir="ltr">

```python
def block_min_max(matrix, row, col, height, width):
    low = high = matrix[row][col]
    for r in range(row, min(row + height, len(matrix))):
        for c in range(col, min(col + width, len(matrix[r]))):
            value = matrix[r][c]
            low = min(low, value)
            high = max(high, value)
    return low, high


def compress_matrix_blocks(matrix, height, width):
    if not matrix or not matrix[0]:
        return []
    result = []
    for r in range(0, len(matrix), height):
        row = []
        for c in range(0, len(matrix[0]), width):
            row.append(block_min_max(matrix, r, c, height, width))
        result.append(row)
    return result
```

</div>

---

## שאלה 4: מבני נתונים וחישוב זיכויים

### דרך הפתרון

מחשבים לכל דיווח השבתה את החפיפה עם תקופת המנוי, רק כאשר סוג השירות מתאים.

מוסיפים את ימי החפיפה לקבוצה כדי להסיר כפילויות.

ממיינים את הימים ומחשבים את הזיכוי לפי מספרם.

### קוד הפתרון

<div dir="ltr">

```python
def subscription_outage_days(subscription, outages):
    days = set()
    for outage in outages:
        if outage["service"] == subscription["service"]:
            start = max(outage["start"], subscription["start"])
            end = min(outage["end"], subscription["end"])
            days.update(range(start, end + 1))
    return sorted(days)


def service_credit_report(subscriptions, outages):
    result = {}
    for subscription in subscriptions:
        count = len(subscription_outage_days(subscription, outages))
        result[subscription["id"]] = (count, count * subscription["daily_credit"])
    return result
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (sum_two_digit_groups(123456)) == (102), "sum_two_digit_groups example 1"
    assert (sum_two_digit_groups(12345)) == (69), "sum_two_digit_groups example 2"
    assert (sum_two_digit_groups(100205)) == (17), "sum_two_digit_groups example 3"
    assert (sum_two_digit_groups(10000)) == (1), "sum_two_digit_groups example 4"
    assert (sum_two_digit_groups(7)) == (7), "sum_two_digit_groups example 5"
    assert (sum_two_digit_groups(0)) == (0), "sum_two_digit_groups example 6"
    assert (repeated_word_pairs("red blue red blue red")) == ([("red", "blue", 2), ("blue", "red", 2)]), "repeated_word_pairs example 7"
    assert (repeated_word_pairs("go go GO")) == ([("go", "go", 2)]), "repeated_word_pairs example 8"
    assert (repeated_word_pairs("A b a B a b")) == ([("a", "b", 3), ("b", "a", 2)]), "repeated_word_pairs example 9"
    assert (repeated_word_pairs("cat dog bird")) == ([]), "repeated_word_pairs example 10"
    assert (repeated_word_pairs("hi, there hi there")) == ([]), "repeated_word_pairs example 11"
    assert (repeated_word_pairs("one")) == ([]), "repeated_word_pairs example 12"
    assert (repeated_word_pairs("")) == ([]), "repeated_word_pairs example 13"
    matrix = [[3, 7, 1, 4, 2], [8, -2, 6, 5, 0], [1, 9, 3, 2, 4]]
    assert (block_min_max(matrix, 0, 0, 2, 2)) == ((-2, 8)), "block_min_max example 14"
    assert (block_min_max(matrix, 0, 2, 2, 3)) == ((0, 6)), "block_min_max example 15"
    assert (block_min_max(matrix, 2, 4, 2, 2)) == ((4, 4)), "block_min_max example 16"
    assert (block_min_max(matrix, 1, 1, 1, 1)) == ((-2, -2)), "block_min_max example 17"
    assert (block_min_max(matrix, 2, 0, 4, 3)) == ((1, 9)), "block_min_max example 18"
    assert (compress_matrix_blocks([[3, 7, 1, 4, 2], [8, -2, 6, 5, 0], [1, 9, 3, 2, 4]], 2, 2)) == ([[(-2, 8), (1, 6), (0, 2)], [(1, 9), (2, 3), (4, 4)]]), "compress_matrix_blocks example 19"
    assert (compress_matrix_blocks([[3, 7, 1, 4, 2], [8, -2, 6, 5, 0], [1, 9, 3, 2, 4]], 5, 3)) == ([[(-2, 9), (0, 5)]]), "compress_matrix_blocks example 20"
    assert (compress_matrix_blocks([[-1, 4, 2]], 1, 2)) == ([[(-1, 4), (2, 2)]]), "compress_matrix_blocks example 21"
    assert (compress_matrix_blocks([[7]], 3, 4)) == ([[(7, 7)]]), "compress_matrix_blocks example 22"
    assert (compress_matrix_blocks([[], []], 2, 2)) == ([]), "compress_matrix_blocks example 23"
    assert (compress_matrix_blocks([], 1, 1)) == ([]), "compress_matrix_blocks example 24"
    subscriptions = [ {"id": 1, "name": "Dana", "service": "Cloud", "start": 2, "end": 8, "daily_credit": 4}, {"id": 2, "name": "Avi", "service": "Cloud", "start": 5, "end": 10, "daily_credit": 3}, {"id": 3, "name": "Noa", "service": "Mail", "start": 1, "end": 6, "daily_credit": 5}, {"id": 4, "name": "Eli", "service": "Storage", "start": 1, "end": 10, "daily_credit": 2} ]
    outages = [ {"service": "Cloud", "start": 1, "end": 3}, {"service": "Cloud", "start": 3, "end": 6}, {"service": "Cloud", "start": 9, "end": 12}, {"service": "Mail", "start": 4, "end": 5} ]
    assert (subscription_outage_days(subscriptions[0], outages)) == ([2, 3, 4, 5, 6]), "subscription_outage_days example 25"
    assert (subscription_outage_days(subscriptions[1], outages)) == ([5, 6, 9, 10]), "subscription_outage_days example 26"
    assert (subscription_outage_days(subscriptions[2], outages)) == ([4, 5]), "subscription_outage_days example 27"
    assert (subscription_outage_days(subscriptions[3], outages)) == ([]), "subscription_outage_days example 28"
    assert (subscription_outage_days(subscriptions[0], [])) == ([]), "subscription_outage_days example 29"
    assert (service_credit_report(subscriptions, outages)) == ({1: (5, 20), 2: (4, 12), 3: (2, 10), 4: (0, 0)}), "service_credit_report example 30"
    assert (service_credit_report(subscriptions, [])) == ({1: (0, 0), 2: (0, 0), 3: (0, 0), 4: (0, 0)}), "service_credit_report example 31"
    assert (service_credit_report([], outages)) == ({}), "service_credit_report example 32"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_049.md) | [כל המבחנים](README.md)

</div>
