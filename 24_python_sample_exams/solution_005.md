<div dir="rtl">

# פתרון מבחן דוגמה 005

[חזרה למבחן](exam_005.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

פונקציית עזר רקורסיבית מחשבת סכום ספרות באמצעות חלוקה שלמה ושארית.

חוזרים על סכימת הספרות עד שהמספר מכיל ספרה אחת.

### קוד הפתרון

<div dir="ltr">

```python
def sum_till_single_digit(num):
    def digit_sum(value):
        if value < 10:
            return value
        return value % 10 + digit_sum(value // 10)

    if num < 10:
        return num
    return sum_till_single_digit(digit_sum(num))
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

ממירים כל שעה למספר דקות מתחילת היממה, תוך טיפול מיוחד בשעה 12.

שארית החלוקה ב־1440 מאפשרת לטפל במעבר ליום הבא.

שעות זהות מייצגות הפרש של 0 דקות, הנחה במקרה שלא הוגדר בשאלה.

### קוד הפתרון

<div dir="ltr">

```python
def counting_minutes(str):
    def to_minutes(time):
        suffix = time[-2:]
        hour, minute = time[:-2].split(":")
        h = int(hour) % 12
        if suffix == "pm":
            h += 12
        return h * 60 + int(minute)

    first, second = str.split("-")
    return (to_minutes(second) - to_minutes(first)) % (24 * 60)
```

</div>

---

## שאלה 3: רשימות

### דרך הפתרון

עוברים על הטווחים הממוינים פעם אחת.

טווחים שלפני הטווח החדש מועתקים, טווחים חופפים מרחיבים אותו, וטווחים שאחריו מועתקים לאחר הכנסת הטווח המאוחד.

תחומים צמודים שאינם חופפים אינם מתמזגים.

### קוד הפתרון

<div dir="ltr">

```python
def merge_intervals(intervals, new_interval):
    result = []
    start, end = new_interval
    inserted = False
    for a, b in intervals:
        if b < start:
            result.append([a, b])
        elif a > end:
            if not inserted:
                result.append([start, end])
                inserted = True
            result.append([a, b])
        else:
            start = min(start, a)
            end = max(end, b)
    if not inserted:
        result.append([start, end])
    return result
```

</div>

---

## שאלה 4: מבני נתונים

### דרך הפתרון

ממפים את הטיפולים לפי מזהה ומחשבים ללקוח את השמות והעלות בסדר המקורי.

בסעיף השני סופרים את כל מופעי הטיפולים, ומחזירים את המובילים לפי סדר מאגר הטיפולים.

עבור לקוח שלא נמצא מוחזר זוג המכיל רשימה ריקה ו־0, מאחר שהמקרה אינו מוגדר בשאלה.

### קוד הפתרון

<div dir="ltr">

```python
def get_treatment_names_for_customer_and_total_price(customers, treatments, customer_name):
    catalog = {t["treatment_id"]: t for t in treatments}
    for customer in customers:
        if customer["name"] == customer_name:
            names = []
            total = 0
            for i in customer["treatments"]:
                names.append(catalog[i]["name"])
                total += catalog[i]["price"]
            return names, total
    return [], 0


def most_popular_treatment(customers, treatments):
    counts = {t["treatment_id"]: 0 for t in treatments}
    for customer in customers:
        for i in customer["treatments"]:
            counts[i] += 1
    highest = max(counts.values(), default=0)
    if highest == 0:
        return []
    return [t["name"] for t in treatments
            if counts[t["treatment_id"]] == highest]
```

</div>

---

## בדיקות הרצה

העתיקו את כל פונקציות הפתרון לקובץ אחד והוסיפו את הפונקציה הבאה.

<div dir="ltr">

```python
def main():
    assert sum_till_single_digit(983) == 2
    assert sum_till_single_digit(98463728) == 2
    assert sum_till_single_digit(999) == 9
    assert sum_till_single_digit(7) == 7
    assert counting_minutes("9:00am-10:00am") == 60
    assert counting_minutes("1:10pm-11:35am") == 1345
    assert counting_minutes("12:00am-12:00pm") == 720
    assert counting_minutes("11:59pm-12:00am") == 1
    assert counting_minutes("12:00am-12:00am") == 0
    assert merge_intervals([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert merge_intervals([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    assert merge_intervals([[1, 2], [3, 5], [8, 10]], [12, 15]) == [[1, 2], [3, 5], [8, 10], [12, 15]]
    assert merge_intervals([], [2, 3]) == [[2, 3]]
    original = [[2, 5]]
    new = merge_intervals(original, [5, 8])
    assert new == [[2, 8]] and original == [[2, 5]]
    assert merge_intervals([[1, 2]], [3, 4]) == [[1, 2], [3, 4]]
    treatments = [{"treatment_id": 101, "name": "Haircut", "price": 80}, {"treatment_id": 103, "name": "Facial", "price": 150}, {"treatment_id": 105, "name": "Highlights", "price": 250}]
    customers = [{"name": "gogo", "treatments": [101]}, {"name": "yoyo", "treatments": [101, 103, 105]}, {"name": "dodo", "treatments": []}]
    assert get_treatment_names_for_customer_and_total_price(customers, treatments, "yoyo") == (["Haircut", "Facial", "Highlights"], 480)
    assert get_treatment_names_for_customer_and_total_price(customers, treatments, "dodo") == ([], 0)
    assert most_popular_treatment(customers, treatments) == ["Haircut"]
    assert most_popular_treatment([customers[1]], treatments) == ["Haircut", "Facial", "Highlights"]
    assert most_popular_treatment([], treatments) == []
```

</div>

הפעילו את הפונקציה מתוך סביבת ההרצה או בעזרת כלי הבדיקות של המאגר.

[חזרה למבחן](exam_005.md) | [כל המבחנים](README.md)

</div>
