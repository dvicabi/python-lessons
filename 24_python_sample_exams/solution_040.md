<div dir="rtl">

# פתרון מבחן דוגמה 040

[חזרה למבחן](exam_040.md) | [כל המבחנים](README.md)

---

מומלץ לפתור את המבחן לפני פתיחת הפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מחשבים פעם אחת את החזקה במחצית המעריך.

מכפילים את התוצאה בעצמה ומוסיפים גורם בסיס במקרה של מעריך אי זוגי.

תנאי העצירה הוא מעריך אפס.

### קוד הפתרון

<div dir="ltr">

```python
def fast_integer_power(base, exponent):
    if exponent == 0:
        return 1
    half = fast_integer_power(base, exponent // 2)
    result = half * half
    if exponent % 2:
        result *= base
    return result
```

</div>

---

## שאלה 2: מחרוזות וסימולציית הקלדה

### דרך הפתרון

משתמשים ברשימת תווים כטקסט פעיל.

כל תו רגיל מתווסף לסופה, וסולמית מסירה את התו האחרון אם יש כזה.

### קוד הפתרון

<div dir="ltr">

```python
def reconstruct_typed_text(keystrokes):
    result = []
    for char in keystrokes:
        if char == "#":
            if result:
                result.pop()
        else:
            result.append(char)
    return "".join(result)
```

</div>

---

## שאלה 3: מטריצות ובדיקת ריבוע לטיני

### דרך הפתרון

רשימה תקינה חייבת להכיל בדיוק את הערכים בטווח הנתון ללא כפילויות.

בודקים שהמטריצה ריבועית ולא ריקה ומפעילים את סעיף א על כל שורה וכל עמודה.

### קוד הפתרון

<div dir="ltr">

```python
def contains_number_range_once(values, size):
    return len(values) == size and set(values) == set(range(1, size + 1))


def is_latin_square(matrix):
    size = len(matrix)
    if size == 0 or any(len(row) != size for row in matrix):
        return False
    for row in matrix:
        if not contains_number_range_once(row, size):
            return False
    for col in range(size):
        values = [row[col] for row in matrix]
        if not contains_number_range_once(values, size):
            return False
    return True
```

</div>

---

## שאלה 4: מבני נתונים ובקרת העברת מידע

### דרך הפתרון

מפרידים בין מספרי חבילות תקינים לבין רשומות לא תקינות.

שומרים מספרי חבילות תקינים בקבוצה כך שכפילות לא תשפיע על השלמת הקובץ.

מרכזים את הקבצים השלמים ואת החבילות החסרות באמצעות סעיף א.

### קוד הפתרון

<div dir="ltr">

```python
def file_packet_status(files, received, file_id):
    file = next((f for f in files if f["id"] == file_id), None)
    if file is None:
        return None, -1
    valid = set()
    invalid = 0
    for record in received:
        if record["file_id"] == file_id:
            packet = record["packet"]
            if 1 <= packet <= file["packets"]:
                valid.add(packet)
            else:
                invalid += 1
    missing = [i for i in range(1, file["packets"] + 1) if i not in valid]
    return missing, invalid


def transmission_report(files, received):
    complete = []
    missing = {}
    invalid = 0
    for file in files:
        absent, count = file_packet_status(files, received, file["id"])
        invalid += count
        if absent:
            missing[file["id"]] = absent
        else:
            complete.append(file["name"])
    return complete, missing, invalid
```

</div>

---

## בדיקות הרצה

הבדיקות מבוססות על הדוגמאות המופיעות במבחן וכוללות בדיקת מצב הקלט כאשר נדרש עדכון במקום.

<div dir="ltr">

```python
def main():
    assert (fast_integer_power(2, 10)) == (1024), "fast_integer_power example 1"
    assert (fast_integer_power(-3, 3)) == (-27), "fast_integer_power example 2"
    assert (fast_integer_power(-3, 4)) == (81), "fast_integer_power example 3"
    assert (fast_integer_power(5, 0)) == (1), "fast_integer_power example 4"
    assert (fast_integer_power(0, 0)) == (1), "fast_integer_power example 5"
    assert (fast_integer_power(0, 7)) == (0), "fast_integer_power example 6"
    assert (fast_integer_power(7, 1)) == (7), "fast_integer_power example 7"
    assert (reconstruct_typed_text("ab#c")) == ("ac"), "reconstruct_typed_text example 8"
    assert (reconstruct_typed_text("abc##D")) == ("aD"), "reconstruct_typed_text example 9"
    assert (reconstruct_typed_text("##A#B")) == ("B"), "reconstruct_typed_text example 10"
    assert (reconstruct_typed_text("hi ##there")) == ("hthere"), "reconstruct_typed_text example 11"
    assert (reconstruct_typed_text("abc###")) == (""), "reconstruct_typed_text example 12"
    assert (reconstruct_typed_text("")) == (""), "reconstruct_typed_text example 13"
    matrix = [ [1, 2, 3], [2, 3, 1], [3, 1, 2] ]
    assert (contains_number_range_once([3, 1, 2], 3)) == (True), "contains_number_range_once example 14"
    assert (contains_number_range_once([1, 1, 2], 3)) == (False), "contains_number_range_once example 15"
    assert (contains_number_range_once([1, 2, 4], 3)) == (False), "contains_number_range_once example 16"
    assert (contains_number_range_once([1, 2], 3)) == (False), "contains_number_range_once example 17"
    assert (contains_number_range_once([1], 1)) == (True), "contains_number_range_once example 18"
    assert (contains_number_range_once([], 3)) == (False), "contains_number_range_once example 19"
    assert (is_latin_square(matrix)) == (True), "is_latin_square example 20"
    assert (is_latin_square([[1, 2], [1, 2]])) == (False), "is_latin_square example 21"
    assert (is_latin_square([[1, 3], [3, 1]])) == (False), "is_latin_square example 22"
    assert (is_latin_square([[1, 2], [2, 1]])) == (True), "is_latin_square example 23"
    assert (is_latin_square([[1, 2], [2]])) == (False), "is_latin_square example 24"
    assert (is_latin_square([[1]])) == (True), "is_latin_square example 25"
    assert (is_latin_square([])) == (False), "is_latin_square example 26"
    files = [ {"id": 1, "name": "Report", "packets": 4}, {"id": 2, "name": "Image", "packets": 3}, {"id": 3, "name": "Backup", "packets": 2} ]
    received = [ {"file_id": 1, "packet": 1}, {"file_id": 1, "packet": 3}, {"file_id": 1, "packet": 3}, {"file_id": 1, "packet": 5}, {"file_id": 2, "packet": 3}, {"file_id": 2, "packet": 1}, {"file_id": 2, "packet": 2}, {"file_id": 2, "packet": 0} ]
    assert (file_packet_status(files, received, 1)) == (([2, 4], 1)), "file_packet_status example 27"
    assert (file_packet_status(files, received, 2)) == (([], 1)), "file_packet_status example 28"
    assert (file_packet_status(files, received, 3)) == (([1, 2], 0)), "file_packet_status example 29"
    assert (file_packet_status(files, received, 9)) == ((None, -1)), "file_packet_status example 30"
    assert (transmission_report(files, received)) == ((["Image"], {1: [2, 4], 3: [1, 2]}, 2)), "transmission_report example 31"
    assert (transmission_report(files, [])) == (([], {1: [1, 2, 3, 4], 2: [1, 2, 3], 3: [1, 2]}, 0)), "transmission_report example 32"
    assert (transmission_report([], [])) == (([], {}, 0)), "transmission_report example 33"
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_040.md) | [כל המבחנים](README.md)

</div>
