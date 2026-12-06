<div dir="rtl">

# פתרון מבחן דוגמה 017

[חזרה למבחן](exam_017.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בכל קריאה מבצעים צעד אחד בדיוק לפי זוגיות המספר.

כאשר מגיעים לאפס אין צעדים נוספים.

### קוד הפתרון

<div dir="ltr">

```python
def count_reduction_steps(num):
    if num == 0:
        return 0
    if num % 2 == 0:
        return 1 + count_reduction_steps(num // 2)
    return 1 + count_reduction_steps(num - 1)
```

</div>

---

## שאלה 2: מחרוזות ושמירה על מבנה טקסט

### דרך הפתרון

מפצלים את המחרוזת לפי רווח רגיל במפורש.

מקטעים ריקים שנוצרים בעקבות רווחים רצופים נשמרים, ולכן לאחר חיבור מחדש הרווחים נמצאים באותם מיקומים.

### קוד הפתרון

<div dir="ltr">

```python
def reverse_words_in_place_text(text):
    return " ".join(word[::-1] for word in text.split(" "))
```

</div>

---

## שאלה 3: מטריצות וסימטריה

### דרך הפתרון

בודקים רק את התאים שמעל האלכסון הראשי כדי להימנע מבדיקות כפולות.

מתקנים את התאים שמתחת לאלכסון לפי רשימת הזוגות שהתקבלה ומחזירים את אורכה.

### קוד הפתרון

<div dir="ltr">

```python
def asymmetric_pairs(matrix):
    result = []
    for r in range(len(matrix)):
        for c in range(r + 1, len(matrix)):
            if matrix[r][c] != matrix[c][r]:
                result.append((r, c))
    return result


def make_symmetric(matrix):
    pairs = asymmetric_pairs(matrix)
    for r, c in pairs:
        matrix[c][r] = matrix[r][c]
    return len(pairs)
```

</div>

---

## שאלה 4: מבני נתונים ומעקב אחר חיישנים

### דרך הפתרון

מאתרים את גבולות המדידה של החיישן וסופרים רק ערכים מחוץ לטווח.

בדוח האזורי מוסיפים את ספירת כל החיישנים ואת שמות החיישנים שבהם נמצאה חריגה.

### קוד הפתרון

<div dir="ltr">

```python
def sensor_fault_count(sensors, measurements, sensor_id):
    sensor = next((s for s in sensors if s["id"] == sensor_id), None)
    if sensor is None:
        return -1
    return sum(m["sensor_id"] == sensor_id and
               (m["value"] < sensor["low"] or m["value"] > sensor["high"])
               for m in measurements)


def zone_fault_report(sensors, measurements):
    result = {}
    for sensor in sensors:
        zone = sensor["zone"]
        total, names = result.get(zone, (0, []))
        count = sensor_fault_count(sensors, measurements, sensor["id"])
        if count > 0:
            names.append(sensor["name"])
        result[zone] = (total + count, names)
    return result
```

</div>

---

## בדיקות הרצה

<div dir="ltr">

```python
def main():
    assert count_reduction_steps(14) == 6
    assert count_reduction_steps(8) == 4
    assert count_reduction_steps(7) == 5
    assert count_reduction_steps(0) == 0
    assert reverse_words_in_place_text("Hello world") == "olleH dlrow"
    assert reverse_words_in_place_text("  abc   def ") == "  cba   fed "
    assert reverse_words_in_place_text("a1! B2") == "!1a 2B"
    assert reverse_words_in_place_text("    ") == "    "
    assert reverse_words_in_place_text("") == ""
    matrix = [[1, 4, 7], [2, 5, 8], [7, 3, 9]]
    assert asymmetric_pairs(matrix) == [(0, 1), (1, 2)]
    assert asymmetric_pairs([[1, 2], [2, 3]]) == []
    assert make_symmetric(matrix) == 2
    assert matrix == [[1, 4, 7], [4, 5, 8], [7, 8, 9]]
    assert make_symmetric(matrix) == 0
    assert make_symmetric([]) == 0
    sensors = [{"id": i, "name": n, "zone": z, "low": l, "high": h} for i, n, z, l, h in [(1, "Temp-A", "A", 10, 30), (2, "Temp-B", "A", 0, 20), (3, "Pressure", "B", 50, 80), (4, "Humidity", "C", 20, 60)]]
    measurements = [{"sensor_id": i, "value": v} for i, v in [(1, 10), (1, 35), (2, -2), (2, 20), (3, 81), (3, 49), (1, 5)]]
    assert sensor_fault_count(sensors, measurements, 1) == 2
    assert sensor_fault_count(sensors, measurements, 2) == 1
    assert sensor_fault_count(sensors, measurements, 3) == 2
    assert sensor_fault_count(sensors, measurements, 4) == 0
    assert sensor_fault_count(sensors, measurements, 9) == -1
    assert zone_fault_report(sensors, measurements) == {"A": (3, ["Temp-A", "Temp-B"]), "B": (2, ["Pressure"]), "C": (0, [])}
    assert zone_fault_report(sensors, []) == {"A": (0, []), "B": (0, []), "C": (0, [])}
    assert zone_fault_report([], []) == {}
```

</div>

להרצה השתמשו בכלי [run_solution_checks.py](run_solution_checks.py).

[חזרה למבחן](exam_017.md) | [כל המבחנים](README.md)

</div>
