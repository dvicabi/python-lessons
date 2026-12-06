<div dir="rtl">

# פתרון מבחן דוגמה 056

[חזרה למבחן](exam_056.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה ושינויי סימן

### דרך הפתרון

שומרים את הסימן האחרון שאינו אפס.

בכל קריאה מתקדמים באינדקס אחד, סופרים שינוי רק בין שני סימנים שונים ומדלגים על אפסים בלי לשנות את הסימן הקודם.

### קוד הפתרון

<div dir="ltr">

```python
def count_sign_changes(numbers):
    def scan(i, previous):
        if i == len(numbers):
            return 0
        value = numbers[i]
        if value == 0:
            return scan(i + 1, previous)
        sign = 1 if value > 0 else -1
        return int(previous != 0 and previous != sign) + scan(i + 1, sign)
    return scan(0, 0)
```

</div>

---

## שאלה 2: מחרוזות ופענוח שמות עמודות

### דרך הפתרון

מאמתים שכל תו הוא אות באנגלית.

ממירים כל אות לערך שבין 1 ל־26 ומכפילים את הסכום המצטבר ב־26 לפני הוספת הערך הבא.

### קוד הפתרון

<div dir="ltr">

```python
def spreadsheet_column_number(label):
    if not label:
        return -1
    total = 0
    for char in label:
        if not ("A" <= char <= "Z" or "a" <= char <= "z"):
            return -1
        total = total * 26 + ord(char.upper()) - ord("A") + 1
    return total
```

</div>

---

## שאלה 3: רשימות וחיפוש מקטע משותף

### דרך הפתרון

מתקדמים במקביל משני אינדקסים עד להבדל הראשון או לסוף אחת הרשימות.

בסעיף ב סורקים את כל זוגות ההתחלות לפי סדר האינדקסים ומעדכנים רק בשיפור ממש.

### קוד הפתרון

<div dir="ltr">

```python
def matching_run_length(first, second, first_index, second_index):
    length = 0
    while first_index + length < len(first) and second_index + length < len(second):
        if first[first_index + length] != second[second_index + length]:
            return length
        length += 1
    return length


def longest_common_block(first, second):
    best = (-1, -1, 0)
    for i in range(len(first)):
        for j in range(len(second)):
            length = matching_run_length(first, second, i, j)
            if length > best[2]:
                best = (i, j, length)
    return best
```

</div>

---

## שאלה 4: מבני נתונים ומעקב אחר תהליך משלוח

### דרך הפתרון

מייצגים את מצבי החבילה באמצעות רשימה מסודרת ואינדקס נוכחי.

רק האירוע הבא מקדם את האינדקס, אירוע זהה למצב הנוכחי אינו משנה דבר, וכל אירוע אחר נספר כשגיאה.

הדוח מקבץ חבילות לפי מצבן הסופי.

### קוד הפתרון

<div dir="ltr">

```python
def parcel_tracking_status(parcels, events, parcel_id):
    if not any(p["id"] == parcel_id for p in parcels):
        return None
    states = ["created", "packed", "shipped", "delivered"]
    current = invalid = 0
    for event in events:
        if event["parcel_id"] == parcel_id:
            status = event["status"]
            if current + 1 < len(states) and status == states[current + 1]:
                current += 1
            elif status != states[current]:
                invalid += 1
    return states[current], invalid


def parcel_tracking_report(parcels, events):
    result = {status: [] for status in ("created", "packed", "shipped", "delivered")}
    invalid = 0
    for parcel in parcels:
        status, count = parcel_tracking_status(parcels, events, parcel["id"])
        result[status].append(parcel["id"])
        invalid += count
    return result, invalid
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (count_sign_changes([2, 0, -3, -1, 0, 4, -5])) == (3)
    assert (count_sign_changes([0, 0, 3, 0, -2, 0])) == (1)
    assert (count_sign_changes([1, 2, 0, 3])) == (0)
    assert (count_sign_changes([0, -4, 0])) == (0)
    assert (count_sign_changes([0, 0])) == (0)
    assert (count_sign_changes([])) == (0)
    assert (spreadsheet_column_number("A")) == (1)
    assert (spreadsheet_column_number("Z")) == (26)
    assert (spreadsheet_column_number("AA")) == (27)
    assert (spreadsheet_column_number("Az")) == (52)
    assert (spreadsheet_column_number("BA")) == (53)
    assert (spreadsheet_column_number("ZZ")) == (702)
    assert (spreadsheet_column_number("AAA")) == (703)
    assert (spreadsheet_column_number("A1")) == (-1)
    assert (spreadsheet_column_number(" A")) == (-1)
    assert (spreadsheet_column_number("")) == (-1)
    first = [4, 1, 2, 3, 2, 3, 4, 8]
    second = [0, 2, 3, 4, 5, 1, 2, 3]
    assert (matching_run_length(first, second, 0, 0)) == (0)
    assert (matching_run_length(first, second, 1, 5)) == (3)
    assert (matching_run_length(first, second, 2, 1)) == (2)
    assert (matching_run_length(first, second, 4, 1)) == (3)
    assert (matching_run_length(first, second, 7, 7)) == (0)
    assert (longest_common_block([4, 1, 2, 3, 2, 3, 4, 8], [0, 2, 3, 4, 5, 1, 2, 3])) == ((1, 5, 3))
    assert (longest_common_block([1, 2, 1, 2], [1, 2])) == ((0, 0, 2))
    assert (longest_common_block([3, 4], [5, 6])) == ((-1, -1, 0))
    assert (longest_common_block([7], [7])) == ((0, 0, 1))
    assert (longest_common_block([], [1, 2])) == ((-1, -1, 0))
    assert (longest_common_block([1, 2, 3], [3, 2, 1])) == ((0, 2, 1))
    statuses = ["created", "packed", "shipped", "delivered"]
    parcels = [ {"id": 1, "recipient": "Dana"}, {"id": 2, "recipient": "Avi"}, {"id": 3, "recipient": "Noa"}, {"id": 4, "recipient": "Dana"} ]
    events = [ {"parcel_id": 1, "status": "packed"}, {"parcel_id": 2, "status": "shipped"}, {"parcel_id": 1, "status": "packed"}, {"parcel_id": 1, "status": "shipped"}, {"parcel_id": 2, "status": "packed"}, {"parcel_id": 2, "status": "shipped"}, {"parcel_id": 1, "status": "delivered"}, {"parcel_id": 1, "status": "shipped"}, {"parcel_id": 3, "status": "packed"} ]
    assert (parcel_tracking_status(parcels, events, 1)) == (("delivered", 1))
    assert (parcel_tracking_status(parcels, events, 2)) == (("shipped", 1))
    assert (parcel_tracking_status(parcels, events, 3)) == (("packed", 0))
    assert (parcel_tracking_status(parcels, events, 4)) == (("created", 0))
    assert (parcel_tracking_status(parcels, events, 9)) == (None)
    assert (parcel_tracking_report(parcels, events)) == (({"created": [4], "packed": [3], "shipped": [2], "delivered": [1]}, 2))
    assert (parcel_tracking_report(parcels, [])) == (({"created": [1, 2, 3, 4], "packed": [], "shipped": [], "delivered": []}, 0))
    assert (parcel_tracking_report([], [])) == (({"created": [], "packed": [], "shipped": [], "delivered": []}, 0))
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_056.md) | [כל המבחנים](README.md)

</div>
