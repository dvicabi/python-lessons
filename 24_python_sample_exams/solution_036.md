<div dir="rtl">

# פתרון מבחן דוגמה 036

[חזרה למבחן](exam_036.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בודקים את שני התווים האחרונים באמצעות אינדקסים.

כל התאמה מוסיפה אחד לאורך הסיומת ומקדמת את האינדקסים שמאלה, עד להבדל או לסיום מחרוזת.

### קוד הפתרון

<div dir="ltr">

```python
def common_suffix_length(first, second):
    def scan(i, j):
        if i < 0 or j < 0 or first[i] != second[j]:
            return 0
        return 1 + scan(i - 1, j - 1)

    return scan(len(first) - 1, len(second) - 1)
```

</div>

---

## שאלה 2: מחרוזות ושחזור סדר מילים

### דרך הפתרון

מפרידים את הספרות מהאותיות בכל מילה וממירים את רצף הספרות לאינדקס.

משבצים את המילה במקום המתאים ברשימת תוצאה ומחברים את כל המילים בסיום.

### קוד הפתרון

<div dir="ltr">

```python
def restore_sentence(text):
    words = text.split()
    result = [""] * len(words)
    for word in words:
        letters = ""
        digits = ""
        for char in word:
            if char.isdigit():
                digits += char
            else:
                letters += char
        result[int(digits) - 1] = letters
    return " ".join(result)
```

</div>

---

## שאלה 3: רשימות וספירת זוגות הפוכים

### דרך הפתרון

סופרים לכל אינדקס רק ערכים קטנים ממש הנמצאים אחריו.

מחברים את הספירות לקבלת מספר הזוגות הכולל ומאתרים את כל האינדקסים בעליי הספירה המרבית החיובית.

### קוד הפתרון

<div dir="ltr">

```python
def smaller_values_after(numbers, index):
    count = 0
    for i in range(index + 1, len(numbers)):
        if numbers[i] < numbers[index]:
            count += 1
    return count


def inversion_report(numbers):
    counts = [smaller_values_after(numbers, i) for i in range(len(numbers))]
    highest = max(counts, default=0)
    indices = [i for i in range(len(counts)) if highest > 0 and counts[i] == highest]
    return sum(counts), counts, indices
```

</div>

---

## שאלה 4: מבני נתונים ותכנון בדיקות תחזוקה

### דרך הפתרון

מאתרים את מד המרחק הגבוה ביותר מבין הבדיקות המוצלחות בלבד.

מחסרים את המרחק שנסע הרכב מאז אותה בדיקה מהמרחק המותר בין בדיקות.

מסווגים לפי מידת הדחיפות וממיינים מהמרחק הקטן לגדול באמצעות מיון יציב.

### קוד הפתרון

<div dir="ltr">

```python
def kilometers_until_service(vehicles, checks, vehicle_id):
    vehicle = next((v for v in vehicles if v["id"] == vehicle_id), None)
    if vehicle is None:
        return None
    last = max((c["odometer"] for c in checks
                if c["vehicle_id"] == vehicle_id and c["result"] == "passed"), default=0)
    return vehicle["interval"] - (vehicle["odometer"] - last)


def service_priority_report(vehicles, checks, warning_distance):
    distances = [(v["plate"], kilometers_until_service(vehicles, checks, v["id"]))
                 for v in vehicles]
    distances.sort(key=lambda pair: pair[1])
    due = [plate for plate, distance in distances if distance <= 0]
    warning = [plate for plate, distance in distances if 0 < distance <= warning_distance]
    return due, warning
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן.

<div dir="ltr">

```python
def main():
    assert (common_suffix_length("running", "walking")) == (3), "common_suffix_length example 1"
    assert (common_suffix_length("report.txt", "file.txt")) == (4), "common_suffix_length example 2"
    assert (common_suffix_length("abc", "xbc")) == (2), "common_suffix_length example 3"
    assert (common_suffix_length("ABC", "abc")) == (0), "common_suffix_length example 4"
    assert (common_suffix_length("test", "test")) == (4), "common_suffix_length example 5"
    assert (common_suffix_length("abc", "")) == (0), "common_suffix_length example 6"
    assert (restore_sentence("world2 1Hello")) == ("Hello world"), "restore_sentence example 7"
    assert (restore_sentence("3Python 1I love2")) == ("I love Python"), "restore_sentence example 8"
    assert (restore_sentence("  2SQL   Learn1   3Today ")) == ("Learn SQL Today"), "restore_sentence example 9"
    assert (restore_sentence("10J 3C 1A 9I 2B 8H 4D 7G 5E 6F")) == ("A B C D E F G H I J"), "restore_sentence example 10"
    assert (restore_sentence("Only1")) == ("Only"), "restore_sentence example 11"
    assert (restore_sentence("")) == (""), "restore_sentence example 12"
    numbers = [5, 1, 4, 2, 2]
    assert (smaller_values_after(numbers, 0)) == (4), "smaller_values_after example 13"
    assert (smaller_values_after(numbers, 1)) == (0), "smaller_values_after example 14"
    assert (smaller_values_after(numbers, 2)) == (2), "smaller_values_after example 15"
    assert (smaller_values_after(numbers, 3)) == (0), "smaller_values_after example 16"
    assert (smaller_values_after(numbers, 4)) == (0), "smaller_values_after example 17"
    assert (smaller_values_after([3, 3, 1], 0)) == (1), "smaller_values_after example 18"
    assert (inversion_report(numbers)) == ((6, [4, 0, 2, 0, 0], [0])), "inversion_report example 19"
    assert (inversion_report([3, 3, 1])) == ((2, [1, 1, 0], [0, 1])), "inversion_report example 20"
    assert (inversion_report([4, 3, 2, 1])) == ((6, [3, 2, 1, 0], [0])), "inversion_report example 21"
    assert (inversion_report([1, 2, 3])) == ((0, [0, 0, 0], [])), "inversion_report example 22"
    assert (inversion_report([-1, -3, -2])) == ((2, [2, 0, 0], [0])), "inversion_report example 23"
    assert (inversion_report([])) == ((0, [], [])), "inversion_report example 24"
    vehicles = [ {"id": 1, "plate": "A12", "odometer": 18500, "interval": 10000}, {"id": 2, "plate": "B34", "odometer": 9800, "interval": 5000}, {"id": 3, "plate": "C56", "odometer": 12000, "interval": 10000}, {"id": 4, "plate": "D78", "odometer": 2000, "interval": 5000} ]
    checks = [ {"vehicle_id": 1, "odometer": 10000, "result": "passed"}, {"vehicle_id": 1, "odometer": 17000, "result": "failed"}, {"vehicle_id": 2, "odometer": 4000, "result": "passed"}, {"vehicle_id": 2, "odometer": 2000, "result": "passed"}, {"vehicle_id": 4, "odometer": 1000, "result": "failed"} ]
    assert (kilometers_until_service(vehicles, checks, 1)) == (1500), "kilometers_until_service example 25"
    assert (kilometers_until_service(vehicles, checks, 2)) == (-800), "kilometers_until_service example 26"
    assert (kilometers_until_service(vehicles, checks, 3)) == (-2000), "kilometers_until_service example 27"
    assert (kilometers_until_service(vehicles, checks, 4)) == (3000), "kilometers_until_service example 28"
    assert (kilometers_until_service(vehicles, checks, 9)) == (None), "kilometers_until_service example 29"
    assert (service_priority_report(vehicles, checks, 2000)) == ((["C56", "B34"], ["A12"])), "service_priority_report example 30"
    assert (service_priority_report(vehicles, checks, 3000)) == ((["C56", "B34"], ["A12", "D78"])), "service_priority_report example 31"
    assert (service_priority_report(vehicles, checks, 0)) == ((["C56", "B34"], [])), "service_priority_report example 32"
    assert (service_priority_report([], [], 1000)) == (([], [])), "service_priority_report example 33"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_036.md) | [כל המבחנים](README.md)

</div>
