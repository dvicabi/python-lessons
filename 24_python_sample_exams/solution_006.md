<div dir="rtl">

# פתרון מבחן דוגמה 006

[חזרה למבחן](exam_006.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

מטפלים תחילה בכל הספרות שמשמאל לספרת היחידות.

אם הספרה זוגית מצרפים אותה למספר שהוחזר מהרקורסיה, ואם היא אי זוגית מחזירים את המספר ללא שינוי.

### קוד הפתרון

<div dir="ltr">

```python
def keep_even_digits(num):
    if num == 0:
        return 0
    rest = keep_even_digits(num // 10)
    digit = num % 10
    if digit % 2 == 0:
        return rest * 10 + digit
    return rest
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

מפרידים את זוגות המפתח והערך ומוסיפים לסכום רק ערכים המורכבים מספרות עשרוניות.

### קוד הפתרון

<div dir="ltr">

```python
def sum_numeric_values(data_string):
    total = 0
    if data_string == "":
        return total
    for item in data_string.split(","):
        key, value = item.split("=", 1)
        if value.isdecimal():
            total += int(value)
    return total
```

</div>

---

## שאלה 3: רשימות

### דרך הפתרון

סורקים את הרשימות לפי סדר השורות ושומרים את מיקום תחילת הרצף ואת מיקום האיבר הקודם.

כאשר הערך החדש אינו גדול מהקודם בדיוק ב־1, סוגרים את הרצף ומתחילים רצף חדש.

בסיום סוגרים את הרצף האחרון.

### קוד הפתרון

<div dir="ltr">

```python
def squeez_lists_to_ranges(the_lists):
    result = []
    start = None
    last_position = None
    last_value = None
    for r in range(len(the_lists)):
        for c in range(len(the_lists[r])):
            value = the_lists[r][c]
            if start is None:
                start = (r, c)
            elif value != last_value + 1:
                result.append([start, last_position])
                start = (r, c)
            last_position = (r, c)
            last_value = value
    if start is not None:
        result.append([start, last_position])
    return result
```

</div>

---

## שאלה 4: מבני נתונים

### דרך הפתרון

מגדירים פונקציית עזר לאיתור רשומה לפי שדה, כדי להימנע מכפילות.

עדכון נסיעה מתבצע רק לאחר איתור הנהג והכביש.

בחישוב הממוצע כל נסיעה נספרת, לרבות חזרה על אותו כביש.

### קוד הפתרון

<div dir="ltr">

```python
def _find_record(records, key, value):
    for record in records:
        if record[key] == value:
            return record
    return None


def add_drive(roads, drivers, car_number, road_name):
    driver = _find_record(drivers, "car_number", car_number)
    road = _find_record(roads, "name", road_name)
    if driver is None or road is None:
        return False
    driver["roads_taken"].append(road["road_id"])
    return True


def average_allowed_speed_for_driver(roads, drivers, driver_name):
    driver = _find_record(drivers, "name", driver_name)
    if driver is None:
        return -1
    taken = driver["roads_taken"]
    if not taken:
        return 0
    speeds = {r["road_id"]: r["speed_limit"] for r in roads}
    return sum(speeds[i] for i in taken) / len(taken)
```

</div>

---

## בדיקות הרצה

העתיקו את כל פונקציות הפתרון לקובץ אחד והוסיפו את הפונקציה הבאה.

<div dir="ltr">

```python
def main():
    assert keep_even_digits(123) == 2
    assert keep_even_digits(24613) == 246
    assert keep_even_digits(90802) == 802
    assert keep_even_digits(135) == 0
    assert keep_even_digits(50) == 0
    assert keep_even_digits(200) == 200
    assert sum_numeric_values("key1=123,key2=abc,key3=111,key123=45ab") == 234
    assert sum_numeric_values("a=0,b=-4,c=005") == 5
    assert sum_numeric_values("a=abc,b=") == 0
    assert sum_numeric_values("") == 0
    assert squeez_lists_to_ranges([[1, 2, 3], [4, 8, 9, 10], [11, 15, 16, 19]]) == [[(0, 0), (1, 0)], [(1, 1), (2, 0)], [(2, 1), (2, 2)], [(2, 3), (2, 3)]]
    assert squeez_lists_to_ranges([]) == []
    assert squeez_lists_to_ranges([[1], [], [2]]) == [[(0, 0), (2, 0)]]
    assert squeez_lists_to_ranges([[3, 3]]) == [[(0, 0), (0, 0)], [(0, 1), (0, 1)]]
    roads = [{"road_id": 201, "name": "Ayalon Highway", "speed_limit": 90}, {"road_id": 203, "name": "Coastal Road", "speed_limit": 100}, {"road_id": 204, "name": "Route 1", "speed_limit": 80}]
    drivers = [{"name": "gogo", "car_number": "12-345-67", "roads_taken": [201, 203]}, {"name": "dodo", "car_number": "55-555-55", "roads_taken": []}]
    assert average_allowed_speed_for_driver(roads, drivers, "gogo") == 95
    assert average_allowed_speed_for_driver(roads, drivers, "dodo") == 0
    assert average_allowed_speed_for_driver(roads, drivers, "missing") == -1
    assert add_drive(roads, drivers, "55-555-55", "Route 1")
    assert drivers[1]["roads_taken"] == [204]
    assert average_allowed_speed_for_driver(roads, drivers, "dodo") == 80
    assert not add_drive(roads, drivers, "55-555-55", "missing")
    assert drivers[1]["roads_taken"] == [204]
```

</div>

הפעילו את הפונקציה מתוך סביבת ההרצה או בעזרת כלי הבדיקות של המאגר.

[חזרה למבחן](exam_006.md) | [כל המבחנים](README.md)

</div>
