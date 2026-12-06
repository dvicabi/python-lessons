<div dir="rtl">

# מבחן דוגמה 007: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_006.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_008.md) | [לפתרון המלא](solution_007.md) | [רמזים ודרכי פתרון](guide_007.md)

---

## הנחיות כלליות

1. פתרו את כל השאלות בקובץ <span dir="ltr"><code>Python</code></span> נפרד.

   השתמשו בחתימות הפונקציות הנתונות, ללא שינוי השמות או מספר הפרמטרים.

2. מותר להוסיף פונקציות עזר.

   בדיקות יש לבצע מתוך הפונקציה <span dir="ltr"><code>main</code></span> בלבד.

3. אין לכתוב קוד מחוץ לפונקציות.

   קוד מחוץ לפונקציות יגרור הפחתה של 5 נקודות.

4. פונקציות עזר לבדיקות יזומנו מתוך <span dir="ltr"><code>main</code></span> בלבד.

   פונקציות עזר לפתרון שאלה יזומנו מתוך פתרון השאלה.

5. קוד שאינו רץ יקבל לכל היותר 75% מניקוד השאלה.

   הקפידו גם על בהירות ויעילות.

6. שמרו את הקוד באופן קבוע ובדקו את פעולתו לפני ההגשה.

---

## שאלה 1: רקורסיה (20 נקודות)

<div dir="ltr">

```python
def list_to_number(lst):
```

</div>

הפונקציה מקבלת רשימה של ספרות ומחזירה את המספר המיוצג על ידי הרשימה.

ניתן להניח שהקלט תקין.

<div dir="ltr">

```python
list_to_number([7, 4, 3])     # 743
list_to_number([7, 0, 4, 3])  # 7043
list_to_number([5])          # 5
list_to_number([7, 4, 3, 0])  # 7430
list_to_number([0])          # 0
list_to_number([0, 0])       # 0
list_to_number([0, 7, 4, 3])  # 743
```

</div>

### הנחיות לפתרון

- אין להמיר את המספר לרשימה, למחרוזת או למבנה נתונים כלשהו (כלומר יש לבצע את ההמרה באופן מספרי, ולא בעזרת מבנה נתונים נוסף).

- אין להשתמש בלולאות.

- ניתן ורצוי לכתוב פונקציות עזר רקורסיביות במידת הצורך.

- ניקוד מלא יינתן לפתרון היעיל ביותר.

פתרון שאינו רקורסיבי או חורג מההנחיות יקבל 0 נקודות.

---

## שאלה 2: מחרוזות (15 נקודות)

כתובת אימייל תקינה עונה על ההנחיות הבאות:

- מורכבת מאותיות אנגליות, ספרות, נקודות, קו תחתון ומקף, נוסף על הסימן <span dir="ltr"><code>@</code></span> המפריד.

- מכילה בדיוק סימן <span dir="ltr"><code>@</code></span> אחד.

- אינה מכילה רווחים.

- יש לפחות תו אחד לפני ואחרי <span dir="ltr"><code>@</code></span>.

- בחלק שאחרי <span dir="ltr"><code>@</code></span> קיימת לפחות נקודה אחת.

<div dir="ltr">

```python
def is_valid_email(email):
```

</div>

הפונקציה מקבלת מחרוזת ומחזירה האם היא כתובת אימייל תקינה בהתאם להנחיות.

### דוגמאות

<div dir="ltr">

```python
is_valid_email("gogo.moko@gmail.com")    # True
is_valid_email("gogo . moko@gmail.com")  # False
is_valid_email("gogo.moko@gmail")        # False
is_valid_email("gogo..moko@gmail.com")   # False
is_valid_email("gogo.moko@gmail..com")   # False
is_valid_email("7gogo.moko@gmail.com")   # True
is_valid_email("7gogo.moko@afeka.ac.il") # True
is_valid_email("7gogo.moko@afeka")      # False
is_valid_email("7gogo.moko@")           # False
is_valid_email("@afeka.ac.il")         # False
```

</div>

### כללים נוספים

- אין לאפשר שתי נקודות רצופות.

- אין לאפשר נקודה בתחילת או בסוף כל אחד משני חלקי הכתובת.

- אין לאפשר קו תחתון בחלק שאחרי סימן <span dir="ltr"><code>@</code></span>.

יש להשתמש באופן מיטבי בפונקציות המובנות של <span dir="ltr"><code>string</code></span>.

פתרון שאינו עושה זאת יקבל ניקוד חלקי.

---

## שאלה 3: מבני נתונים (30 נקודות)

במערכת נשמר מידע על אסטרונאוטים שיוצאים למשימות בכוכבי לכת שונים.

<div dir="ltr">

```python
missions = [
    {"id": 301, "planet": "Mars", "difficulty": 4, "crystals": 30},
    {"id": 302, "planet": "Venus", "difficulty": 7, "crystals": 50},
    {"id": 303, "planet": "Mars", "difficulty": 6, "crystals": 45},
    {"id": 304, "planet": "Jupiter", "difficulty": 9, "crystals": 80},
    {"id": 305, "planet": "Saturn", "difficulty": 8, "crystals": 65},
    {"id": 306, "planet": "Jupiter", "difficulty": 4, "crystals": 40}
]

astronauts = [
    {"name": "Nova", "rank": 5, "missions": [301, 303]},
    {"name": "Orion", "rank": 8, "missions": [302, 304]},
    {"name": "Luna", "rank": 6, "missions": [301, 302, 305]},
    {"name": "Zero", "rank": 3, "missions": [306]}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def get_missions_on_planet(missions, planet_name):
```

</div>

הפונקציה מקבלת רשימת משימות ושם כוכב לכת ומחזירה רשימה של המספרים המזהים של המשימות שיגיעו לכוכב הלכת.

<div dir="ltr">

```python
get_missions_on_planet(missions, "Mars")     # [301, 303]
get_missions_on_planet(missions, "Venus")    # [302]
get_missions_on_planet(missions, "Jupiter")  # [304, 306]
get_missions_on_planet(missions, "Saturn")   # [305]
```

</div>

יש להקפיד על מודולריות.

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def get_astronauts_on_planet(astronauts, missions, planet_name):
```

</div>

הפונקציה מקבלת רשימת אסטרונאוטים, רשימת משימות ושם כוכב לכת ומחזירה קבוצה (<span dir="ltr"><code>set</code></span>, ללא כפילויות) של שמות כל האסטרונאוטים שיגיעו לכוכב במסגרת המשימות שאליהן שובצו.

<div dir="ltr">

```python
get_astronauts_on_planet(astronauts, missions, "Mars")     # {"Nova", "Luna"}
get_astronauts_on_planet(astronauts, missions, "Venus")    # {"Luna", "Orion"}
get_astronauts_on_planet(astronauts, missions, "Jupiter")  # {"Zero", "Orion"}
get_astronauts_on_planet(astronauts, missions, "Saturn")   # {"Luna"}
```

</div>

---

## שאלה 4: אלגוריתמיקה (35 נקודות)

יום עבודה מתחיל בשעה <span dir="ltr"><code>08:00</code></span> ומסתיים בשעה <span dir="ltr"><code>18:00</code></span>.

לוח הפגישות של עובד מיוצג באמצעות רשימה של <span dir="ltr"><code>tuples</code></span>, כאשר בכל <span dir="ltr"><code>tuple</code></span> שני מספרים שלמים המייצגים שעת התחלה ושעת סיום של פגישה.

<div dir="ltr">

```python
meetings = [
    (900, 1030),
    (1115, 1200),
    (1400, 1530)
]
```

</div>

דוגמאות לייצוג שעות:

<div dir="ltr">

```text
900  = 09:00
1115 = 11:15
```

</div>

### הנחות

- כל השעות תקינות.

- שעת ההתחלה של כל פגישה מוקדמת משעת הסיום.

- הפגישות מסודרות לפי שעת התחלה.

- אין חפיפה בין פגישות.

- כל הפגישות מתקיימות בין <span dir="ltr"><code>08:00</code></span> ל־<span dir="ltr"><code>18:00</code></span>.

### סעיף א: המרת שעה למספר דקות (5 נקודות)

<div dir="ltr">

```python
def time_to_minutes(time):
```

</div>

הפונקציה מקבלת שעה כמספר שלם בפורמט <span dir="ltr"><code>HHMM</code></span> ומחזירה את מספר הדקות שעברו מתחילת היממה.

<div dir="ltr">

```python
time_to_minutes(930)  # 570
```

</div>

9 שעות ו־30 דקות הן 570 דקות.

### סעיף ב: חישוב משך פגישה (5 נקודות)

<div dir="ltr">

```python
def meeting_duration(meeting):
```

</div>

הפונקציה מקבלת <span dir="ltr"><code>tuple</code></span> המתאר פגישה <span dir="ltr"><code>(start_time, end_time)</code></span>, ומחזירה את משכה בדקות.

חובה להשתמש בפונקציה <span dir="ltr"><code>time_to_minutes</code></span> מסעיף א.

<div dir="ltr">

```python
meeting_duration((915, 1000))  # 45
```

</div>

### סעיף ג: חישוב הזמן הכולל בפגישות (5 נקודות)

<div dir="ltr">

```python
def total_meetings_time(meetings):
```

</div>

הפונקציה מקבלת רשימת פגישות ומחזירה את מספר הדקות הכולל שבהן העובד נמצא בפגישות.

חובה להשתמש בפונקציה <span dir="ltr"><code>meeting_duration</code></span> מסעיף ב.

<div dir="ltr">

```python
meetings = [
    (900, 1000),
    (1130, 1200),
    (1500, 1630)
]

total_meetings_time(meetings)  # 180
```

</div>

### סעיף ד: מציאת פרק הזמן הפנוי הארוך ביותר (10 נקודות)

<div dir="ltr">

```python
def longest_free_time(meetings):
```

</div>

הפונקציה מקבלת רשימת פגישות ומחזירה את אורך פרק הזמן הפנוי הארוך ביותר במהלך יום העבודה, בדקות.

יש לקחת בחשבון את פרקי הזמן הבאים:

- מתחילת יום העבודה ועד הפגישה הראשונה.

- בין כל שתי פגישות עוקבות.

- מסיום הפגישה האחרונה ועד סוף יום העבודה.

אם הרשימה ריקה, יש להחזיר 600.

<div dir="ltr">

```python
meetings = [
    (900, 1000),
    (1100, 1300),
    (1530, 1700)
]

longest_free_time(meetings)  # 150
```

</div>

פרקי הזמן הפנויים בדקות:

<div dir="ltr">

```text
08:00 - 09:00 = 60
10:00 - 11:00 = 60
13:00 - 15:30 = 150
17:00 - 18:00 = 60
```

</div>

### סעיף ה: מציאת מועד לפגישה חדשה (10 נקודות)

<div dir="ltr">

```python
def find_available_time(meetings, duration):
```

</div>

הפונקציה מקבלת רשימת פגישות ואת משך הפגישה החדשה בדקות.

יש למצוא את פרק הזמן הפנוי הראשון שבו ניתן לקיים את הפגישה החדשה.

אם נמצא פרק זמן מתאים, יש להחזיר את שעת תחילת הפגישה בפורמט <span dir="ltr"><code>HHMM</code></span>.

אחרת יש להחזיר <span dir="ltr"><code>-1</code></span>.

<div dir="ltr">

```python
meetings = [
    (900, 1000),
    (1100, 1300),
    (1530, 1700)
]

find_available_time(meetings, 90)  # 1300
```

</div>

בשעה <span dir="ltr"><code>13:00</code></span> מתחיל חלון זמן פנוי המתאים לפגישה באורך 90 דקות.

---

[המבחן הקודם](exam_006.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_008.md) | [לפתרון המלא](solution_007.md) | [רמזים ודרכי פתרון](guide_007.md)

</div>
