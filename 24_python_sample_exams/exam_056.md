<div dir="rtl">

# מבחן דוגמה 056: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_055.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_057.md) | [לפתרון המלא](solution_056.md) | [רמזים ודרכי פתרון](guide_056.md)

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

## שאלה 1: רקורסיה ושינויי סימן (20 נקודות)

נתונה רשימת מספרים שלמים.

כתבו פונקציה רקורסיבית הסופרת כמה פעמים משתנה הסימן של הערכים ברשימה בין חיובי לשלילי או בין שלילי לחיובי.

<div dir="ltr">

```python
def count_sign_changes(numbers):
```

</div>

יש להתעלם מאפסים לצורך בדיקת הסימן.

שינוי סימן יכול להתרחש גם בין שני מספרים שמפרידים ביניהם אפס אחד או כמה אפסים.

האיבר הראשון השונה מאפס אינו נחשב לשינוי סימן.

אם אין ברשימה לפחות שני מספרים שונים מאפס, יש להחזיר 0.

### דוגמאות

<div dir="ltr">

```python
count_sign_changes([2, 0, -3, -1, 0, 4, -5])
# 3

count_sign_changes([0, 0, 3, 0, -2, 0])
# 1

count_sign_changes([1, 2, 0, 3])
# 0

count_sign_changes([0, -4, 0])
# 0

count_sign_changes([0, 0])
# 0

count_sign_changes([])
# 0
```

</div>

### הנחיות לפתרון

- אין להשתמש בלולאות, בחיתוך רשימות או ברשימה חדשה ללא אפסים.

- מותר להגדיר פונקציית עזר המקבלת אינדקס ואת הסימן האחרון שנבדק.

- נדרש זמן ריצה ליניארי ביחס לאורך הרשימה.

- אין לשנות את הרשימה.

פתרון שאינו רקורסיבי יקבל 0 נקודות.

---

## שאלה 2: מחרוזות ופענוח שמות עמודות (15 נקודות)

בתוכנת גיליונות נתונים שמות העמודות מורכבים מאותיות באנגלית.

כל שם מייצג מספר עמודה חיובי.

האות הראשונה באלפבית מייצגת 1 והאות האחרונה מייצגת 26.

לאחר העמודה ה־26 מופיעים שמות בני שתי אותיות, ולאחריהם שמות ארוכים יותר.

<div dir="ltr">

```python
# A = 1
# Z = 26
# AA = 27
# AB = 28
```

</div>

<div dir="ltr">

```python
def spreadsheet_column_number(label):
```

</div>

יש לחשב את מספר העמודה על ידי סריקת האותיות משמאל לימין.

בכל שלב מכפילים את הערך המצטבר ב־26 ומוסיפים את ערך האות הנוכחית, בין 1 ל־26.

יש לקבל גם אותיות קטנות וגם אותיות גדולות.

שם ריק או שם המכיל תו שאינו אות באנגלית נחשב ללא תקין, ויש להחזיר עבורו מינוס 1.

### דוגמאות

<div dir="ltr">

```python
spreadsheet_column_number("A")
# 1

spreadsheet_column_number("Z")
# 26

spreadsheet_column_number("AA")
# 27

spreadsheet_column_number("Az")
# 52

spreadsheet_column_number("BA")
# 53

spreadsheet_column_number("ZZ")
# 702

spreadsheet_column_number("AAA")
# 703

spreadsheet_column_number("A1")
# -1

spreadsheet_column_number(" A")
# -1

spreadsheet_column_number("")
# -1
```

</div>

אין להשתמש בספריית גיליונות נתונים.

מותר להשתמש בפונקציה המובנית <span dir="ltr"><code>ord</code></span> ובפונקציות המובנות של מחרוזות.

---

## שאלה 3: רשימות וחיפוש מקטע משותף (35 נקודות)

נתונות שתי רשימות של מספרים שלמים.

מקטע משותף הוא רצף של ערכים סמוכים המופיע באותו סדר בשתי הרשימות.

אורך המקטע נמדד במספר האיברים שבו.

<div dir="ltr">

```python
first = [4, 1, 2, 3, 2, 3, 4, 8]
second = [0, 2, 3, 4, 5, 1, 2, 3]
```

</div>

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def matching_run_length(first, second, first_index, second_index):
```

</div>

יש להחזיר את אורך רצף הערכים הזהים המתחיל בדיוק בשני האינדקסים הנתונים.

יש להתקדם בשתי הרשימות במקביל ולהפסיק בהבדל הראשון או בסוף אחת הרשימות.

ניתן להניח ששני האינדקסים תקינים.

אין ליצור רשימות עזר או לשנות את רשימות הקלט.

### דוגמאות

<div dir="ltr">

```python
matching_run_length(first, second, 0, 0)  # 0
matching_run_length(first, second, 1, 5)  # 3
matching_run_length(first, second, 2, 1)  # 2
matching_run_length(first, second, 4, 1)  # 3
matching_run_length(first, second, 7, 7)  # 0
```

</div>

### סעיף ב (20 נקודות)

<div dir="ltr">

```python
def longest_common_block(first, second):
```

</div>

יש להחזיר שלשה מסוג <span dir="ltr"><code>tuple</code></span> המכילה את אינדקס ההתחלה ברשימה הראשונה, את אינדקס ההתחלה ברשימה השנייה ואת אורך המקטע המשותף הארוך ביותר.

במקרה של שוויון באורך יש לבחור תחילה את אינדקס ההתחלה הקטן ביותר ברשימה הראשונה, ולאחר מכן את אינדקס ההתחלה הקטן ביותר ברשימה השנייה.

אם אין ערך משותף או שאחת הרשימות ריקה, יש להחזיר שני ערכים של מינוס 1 ואת המספר 0.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את הרשימות.

### דוגמאות

<div dir="ltr">

```python
longest_common_block([4, 1, 2, 3, 2, 3, 4, 8], [0, 2, 3, 4, 5, 1, 2, 3])
# (1, 5, 3)

longest_common_block([1, 2, 1, 2], [1, 2])
# (0, 0, 2)

longest_common_block([3, 4], [5, 6])
# (-1, -1, 0)

longest_common_block([7], [7])
# (0, 0, 1)

longest_common_block([], [1, 2])
# (-1, -1, 0)

longest_common_block([1, 2, 3], [3, 2, 1])
# (0, 2, 1)
```

</div>

---

## שאלה 4: מבני נתונים ומעקב אחר תהליך משלוח (30 נקודות)

מערכת משלוחים מנהלת מאגר חבילות ומאגר אירועים.

לכל חבילה מזהה ייחודי ושם נמען.

לכל אירוע מזהה חבילה ושם מצב.

כל חבילה מתחילה במצב הראשון ברצף המצבים הבא:

<div dir="ltr">

```python
statuses = ["created", "packed", "shipped", "delivered"]
```

</div>

אירוע יכול לקדם חבילה למצב הבא בלבד.

אירוע החוזר על המצב הנוכחי נחשב תקין ואינו משנה דבר.

כל ניסיון לדלג על שלב, לחזור למצב קודם או לעבור למצב בלתי מוכר נחשב אירוע לא תקין ואינו משנה את מצב החבילה.

יש לעבד אירועים לפי סדר הופעתם במאגר.

ניתן להניח שכל מזהי החבילות באירועים תקינים.

<div dir="ltr">

```python
parcels = [
    {"id": 1, "recipient": "Dana"},
    {"id": 2, "recipient": "Avi"},
    {"id": 3, "recipient": "Noa"},
    {"id": 4, "recipient": "Dana"}
]

events = [
    {"parcel_id": 1, "status": "packed"},
    {"parcel_id": 2, "status": "shipped"},
    {"parcel_id": 1, "status": "packed"},
    {"parcel_id": 1, "status": "shipped"},
    {"parcel_id": 2, "status": "packed"},
    {"parcel_id": 2, "status": "shipped"},
    {"parcel_id": 1, "status": "delivered"},
    {"parcel_id": 1, "status": "shipped"},
    {"parcel_id": 3, "status": "packed"}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def parcel_tracking_status(parcels, events, parcel_id):
```

</div>

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span> המכיל את המצב הסופי של החבילה ואת מספר האירועים הלא תקינים שלה.

אם החבילה אינה קיימת, יש להחזיר <span dir="ltr"><code>None</code></span>.

חבילה שאין עבורה אירועים נשארת במצב הראשון ומספר האירועים הלא תקינים שלה הוא 0.

אין לשנות את המאגרים.

<div dir="ltr">

```python
parcel_tracking_status(parcels, events, 1)
# ("delivered", 1)

parcel_tracking_status(parcels, events, 2)
# ("shipped", 1)

parcel_tracking_status(parcels, events, 3)
# ("packed", 0)

parcel_tracking_status(parcels, events, 4)
# ("created", 0)

parcel_tracking_status(parcels, events, 9)
# None
```

</div>

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def parcel_tracking_report(parcels, events):
```

</div>

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span>.

הערך הראשון הוא מילון המכיל את כל ארבעת המצבים האפשריים ורשימת מזהי החבילות הנמצאות בכל מצב לאחר עיבוד האירועים.

יש לשמור על סדר החבילות במאגר בתוך כל רשימה.

הערך השני הוא מספר האירועים הלא תקינים בכל החבילות יחד.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את המאגרים.

### דוגמאות

<div dir="ltr">

```python
parcel_tracking_report(parcels, events)
# ({"created": [4], "packed": [3], "shipped": [2], "delivered": [1]}, 2)

parcel_tracking_report(parcels, [])
# ({"created": [1, 2, 3, 4], "packed": [], "shipped": [], "delivered": []}, 0)

parcel_tracking_report([], [])
# ({"created": [], "packed": [], "shipped": [], "delivered": []}, 0)
```

</div>

---

[המבחן הקודם](exam_055.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_057.md) | [לפתרון המלא](solution_056.md) | [רמזים ודרכי פתרון](guide_056.md)

</div>
