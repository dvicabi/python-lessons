<div dir="rtl">

# פתרון מבחן דוגמה 007

[חזרה למבחן](exam_007.md) | [כל המבחנים](README.md)

---

מומלץ לנסות לפתור כל שאלה באופן עצמאי לפני צפייה בפתרון.

## שאלה 1: רקורסיה

### דרך הפתרון

בונים את המספר באמצעות ערך מצטבר.

בכל שלב מכפילים את הערך ב־10 ומוסיפים את הספרה הנוכחית.

### קוד הפתרון

<div dir="ltr">

```python
def list_to_number(lst):
    def build(index, value):
        if index == len(lst):
            return value
        return build(index + 1, value * 10 + lst[index])

    return build(0, 0)
```

</div>

---

## שאלה 2: מחרוזות

### דרך הפתרון

בודקים את מספר סימני השטרודל, את שני חלקי הכתובת ואת התווים המותרים.

מקפידים גם על הכללים הנוספים המופיעים במבחן.

הבדיקה מיועדת לכללי התרגיל ולא לתקן המלא של כתובות דואר אלקטרוני.

### קוד הפתרון

<div dir="ltr">

```python
def is_valid_email(email):
    if email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if not local or not domain or "." not in domain:
        return False
    if local.startswith(".") or local.endswith("."):
        return False
    if domain.startswith(".") or domain.endswith("."):
        return False
    if ".." in local or ".." in domain:
        return False
    for char in local:
        if not (char.isascii() and (char.isalnum() or char in "._-")):
            return False
    for char in domain:
        if not (char.isascii() and (char.isalnum() or char in ".-")):
            return False
    return True
```

</div>

---

## שאלה 3: מבני נתונים

### דרך הפתרון

מאתרים את מזהי המשימות בכוכב המבוקש.

לאחר מכן בודקים אם לאסטרונאוט יש לפחות משימה אחת מהמזהים האלה, ומוסיפים את שמו לקבוצה.

### קוד הפתרון

<div dir="ltr">

```python
def get_missions_on_planet(missions, planet_name):
    return [m["id"] for m in missions if m["planet"] == planet_name]


def get_astronauts_on_planet(astronauts, missions, planet_name):
    ids = set(get_missions_on_planet(missions, planet_name))
    result = set()
    for astronaut in astronauts:
        if ids.intersection(astronaut["missions"]):
            result.add(astronaut["name"])
    return result
```

</div>

---

## שאלה 4: אלגוריתמיקה

### דרך הפתרון

ממירים את כל השעות לדקות כדי לבצע פעולות חיבור וחיסור באופן אחיד.

סורקים את הפגישות לפי סדרן ומחשבים את החלונות הפנויים, לרבות תחילת היום וסופו.

לחיפוש פגישה מחזירים את החלון הראשון שאורכו מספיק, ובסוף ממירים חזרה לפורמט השעה.

### קוד הפתרון

<div dir="ltr">

```python
def time_to_minutes(time):
    return (time // 100) * 60 + time % 100


def meeting_duration(meeting):
    return time_to_minutes(meeting[1]) - time_to_minutes(meeting[0])


def total_meetings_time(meetings):
    return sum(meeting_duration(meeting) for meeting in meetings)


def _free_intervals(meetings):
    current = time_to_minutes(800)
    for start, end in meetings:
        start_minutes = time_to_minutes(start)
        yield current, start_minutes
        current = time_to_minutes(end)
    yield current, time_to_minutes(1800)


def longest_free_time(meetings):
    longest = 0
    for start, end in _free_intervals(meetings):
        longest = max(longest, end - start)
    return longest


def find_available_time(meetings, duration):
    for start, end in _free_intervals(meetings):
        if end - start >= duration:
            return (start // 60) * 100 + start % 60
    return -1
```

</div>

---

## בדיקות הרצה

העתיקו את כל פונקציות הפתרון לקובץ אחד והוסיפו את הפונקציה הבאה.

<div dir="ltr">

```python
def main():
    assert list_to_number([7, 4, 3]) == 743
    assert list_to_number([7, 0, 4, 3]) == 7043
    assert list_to_number([7, 4, 3, 0]) == 7430
    assert list_to_number([0, 7, 4, 3]) == 743
    assert list_to_number([0, 0]) == 0
    assert list_to_number([]) == 0
    assert is_valid_email("gogo.moko@gmail.com")
    assert not is_valid_email("gogo . moko@gmail.com")
    assert not is_valid_email("gogo.moko@gmail")
    assert not is_valid_email("gogo..moko@gmail.com")
    assert not is_valid_email("gogo.moko@gmail..com")
    assert is_valid_email("7gogo.moko@example.test")
    assert not is_valid_email("7gogo.moko@")
    assert not is_valid_email("@example.test")
    assert not is_valid_email("a@b_.com")
    assert not is_valid_email("a.@b.com")
    assert not is_valid_email("a@b.com.")
    assert not is_valid_email("é@b.com")
    missions = [{"id": 301, "planet": "Mars"}, {"id": 302, "planet": "Venus"}, {"id": 303, "planet": "Mars"}, {"id": 304, "planet": "Jupiter"}, {"id": 305, "planet": "Saturn"}, {"id": 306, "planet": "Jupiter"}]
    astronauts = [{"name": "Nova", "missions": [301, 303]}, {"name": "Orion", "missions": [302, 304]}, {"name": "Luna", "missions": [301, 302, 305]}, {"name": "Zero", "missions": [306]}]
    assert get_missions_on_planet(missions, "Mars") == [301, 303]
    assert get_missions_on_planet(missions, "Jupiter") == [304, 306]
    assert get_missions_on_planet(missions, "Earth") == []
    assert get_astronauts_on_planet(astronauts, missions, "Mars") == {"Nova", "Luna"}
    assert get_astronauts_on_planet(astronauts, missions, "Jupiter") == {"Zero", "Orion"}
    assert get_astronauts_on_planet(astronauts, missions, "Earth") == set()
    assert time_to_minutes(930) == 570
    assert time_to_minutes(0) == 0
    assert meeting_duration((915, 1000)) == 45
    assert total_meetings_time([(900, 1000), (1130, 1200), (1500, 1630)]) == 180
    assert total_meetings_time([]) == 0
    meetings = [(900, 1000), (1100, 1300), (1530, 1700)]
    assert longest_free_time(meetings) == 150
    assert longest_free_time([]) == 600
    assert longest_free_time([(800, 1800)]) == 0
    assert find_available_time(meetings, 90) == 1300
    assert find_available_time(meetings, 60) == 800
    assert find_available_time(meetings, 151) == -1
    assert find_available_time([], 600) == 800
    assert find_available_time([(800, 1800)], 1) == -1
```

</div>

הפעילו את הפונקציה מתוך סביבת ההרצה או בעזרת כלי הבדיקות של המאגר.

[חזרה למבחן](exam_007.md) | [כל המבחנים](README.md)

</div>
