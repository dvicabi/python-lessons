<div dir="rtl">

# מבחן דוגמה 035: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_034.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_036.md) | [לפתרון המלא](solution_035.md)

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

נתונה מחרוזת של תווים.

כתבו פונקציה רקורסיבית הבודקת האם ניתן לקרוא את המחרוזת באותו אופן משני הכיוונים, כאשר מתעלמים מרווחים רגילים.

<div dir="ltr">

```python
def is_space_ignored_palindrome(text):
```

</div>

יש להתעלם אך ורק מתווי רווח.

יש להשוות את יתר התווים באופן מדויק, כולל הבדלים בין אותיות גדולות לקטנות.

מחרוזת ריקה או מחרוזת המכילה רווחים בלבד נחשבת לפלינדרום.

### דוגמאות

<div dir="ltr">

```python
is_space_ignored_palindrome("ab ba")      # True
is_space_ignored_palindrome("a b c b a")  # True
is_space_ignored_palindrome("ab ca")      # False
is_space_ignored_palindrome("A a")        # False
is_space_ignored_palindrome("  x ")       # True
is_space_ignored_palindrome("   ")        # True
is_space_ignored_palindrome("")            # True
```

</div>

### הנחיות לפתרון

- אין להשתמש בלולאות או בחיתוך מחרוזות.

- אין ליצור עותק של המחרוזת ללא רווחים או עותק הפוך.

- מותר להגדיר פונקציית עזר המקבלת את אינדקסי שני קצות תחום הבדיקה.

- נדרש זמן ריצה <span dir="ltr"><code>O(n)</code></span> או טוב יותר.

פתרון שאינו רקורסיבי יקבל 0 נקודות.

---

## שאלה 2: מחרוזות והשוואת שמות קבצים (15 נקודות)

מערכת אחסון מקבלת רשימה של שמות קבצים.

סיומת קובץ מוגדרת כרצף התווים המופיע לאחר הנקודה האחרונה בשם.

שם שאינו מכיל נקודה נחשב לשם ללא סיומת.

גם שם המתחיל בנקודה ומכיל נקודה אחת בלבד נחשב לשם ללא סיומת.

שם המסתיים בנקודה נחשב לשם ללא סיומת.

כתבו את הפונקציה הבאה:

<div dir="ltr">

```python
def group_files_by_extension(files):
```

</div>

הפונקציה תחזיר מילון שבו המפתחות הם סיומות הקבצים באותיות קטנות.

עבור קבצים ללא סיומת יש להשתמש במפתח שהוא מחרוזת ריקה.

כל ערך במילון יהיה רשימת שמות הקבצים המתאימים לפי סדר הופעתם המקורי.

יש לשמור על השמות המקוריים, כולל אותיות גדולות ומופעים חוזרים.

ניתן להניח ששמות הקבצים אינם ריקים ואינם כוללים נתיבי תיקיות.

### דוגמאות

<div dir="ltr">

```python
group_files_by_extension(
    ["a.TXT", "photo.jpg", ".config", "archive.tar.GZ", "b.txt", "readme", "x."]
)
# {
#     "txt": ["a.TXT", "b.txt"],
#     "jpg": ["photo.jpg"],
#     "": [".config", "readme", "x."],
#     "gz": ["archive.tar.GZ"]
# }

group_files_by_extension([".env.local", "a.PY", "a.PY"])
# {"local": [".env.local"], "py": ["a.PY", "a.PY"]}

group_files_by_extension([])
# {}
```

</div>

יש להשתמש באופן מתאים בפונקציות המובנות של מחרוזות.

---

## שאלה 3: רשימות ומיון לפי דירוג יחסי (35 נקודות)

נתונה רשימה של תוצאות שהתקבלו בתחרות.

כל תוצאה היא מספר שלם, ותוצאה גבוהה יותר נחשבת טובה יותר.

הדירוג של מתחרה מוגדר כמספר המתחרים שקיבלו תוצאה גבוהה ממנו בתוספת 1.

מתחרים בעלי תוצאות זהות מקבלים אותו דירוג.

<div dir="ltr">

```python
scores = [80, 100, 80, 90, 100, 60]
```

</div>

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def competition_rank(scores, index):
```

</div>

הפונקציה מקבלת רשימת תוצאות ואינדקס מתחרה תקין.

יש להחזיר את דירוג המתחרה לפי ההגדרה.

אין לשנות או למיין את הרשימה המקורית.

### דוגמאות

<div dir="ltr">

```python
competition_rank(scores, 0)  # 4
competition_rank(scores, 1)  # 1
competition_rank(scores, 3)  # 3
competition_rank(scores, 5)  # 6
competition_rank([-7, -3, -7], 0)  # 2
competition_rank([5], 0)     # 1
```

</div>

בדוגמה הראשונה שלושה מתחרים השיגו תוצאה גבוהה מ־80, ולכן הדירוג הוא 4.

### סעיף ב (20 נקודות)

<div dir="ltr">

```python
def ranked_score_groups(scores):
```

</div>

הפונקציה מקבלת רשימת תוצאות ומחזירה רשימה של זוגות מסוג <span dir="ltr"><code>tuple</code></span>.

כל זוג מכיל דירוג ורשימת האינדקסים של כל המתחרים שקיבלו אותו דירוג.

יש לסדר את הזוגות לפי הדירוג בסדר עולה.

בתוך כל זוג יש לשמור על סדר האינדקסים המקורי.

אין ליצור קבוצות עבור דירוגים שאף מתחרה לא קיבל.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את הרשימה.

### דוגמאות

<div dir="ltr">

```python
ranked_score_groups(scores)
# [(1, [1, 4]), (3, [3]), (4, [0, 2]), (6, [5])]

ranked_score_groups([7, 7, 7])
# [(1, [0, 1, 2])]

ranked_score_groups([-4, -1, -4])
# [(1, [1]), (2, [0, 2])]

ranked_score_groups([])
# []
```

</div>

מותר למיין רשימת דירוגים חדשה שנוצרה במהלך הפתרון.

---

## שאלה 4: מבני נתונים וניהול השאלת ציוד (30 נקודות)

מרכז למידה מנהל מאגר סוגי ציוד ומאגר השאלות.

לכל סוג ציוד יש מזהה ייחודי, שם, מספר יחידות כולל ומשך השאלה מרבי בימים.

כל השאלה כוללת מזהה ציוד, מזהה שואל, יום השאלה ויום החזרה.

יום החזרה יכול להיות <span dir="ltr"><code>None</code></span> כאשר הציוד עדיין לא הוחזר.

כל השאלה מתייחסת ליחידה אחת של ציוד.

לצורך השאלה נבדק מצב הציוד בסוף היום הנתון.

יחידה שהושאלה עד היום הנתון ולא הוחזרה עד סוף אותו יום נחשבת מושאלת.

ניתן להניח שיום החזרה אינו מוקדם מיום ההשאלה ושמאגר ההשאלות אינו מכיל מצב שבו מספר היחידות המושאלות עולה על מספר היחידות הכולל.

<div dir="ltr">

```python
equipment = [
    {"id": 1, "name": "Laptop", "total": 4, "max_days": 5},
    {"id": 2, "name": "Camera", "total": 2, "max_days": 3},
    {"id": 3, "name": "Projector", "total": 1, "max_days": 2}
]

loans = [
    {"equipment_id": 1, "borrower_id": 101, "start": 2, "returned": None},
    {"equipment_id": 1, "borrower_id": 102, "start": 5, "returned": 8},
    {"equipment_id": 1, "borrower_id": 103, "start": 9, "returned": None},
    {"equipment_id": 2, "borrower_id": 101, "start": 6, "returned": None},
    {"equipment_id": 2, "borrower_id": 104, "start": 12, "returned": None}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def equipment_status(equipment, loans, equipment_id, today):
```

</div>

הפונקציה מקבלת את שני המאגרים, מזהה ציוד ואת היום הנבדק.

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span> המכיל את מספר היחידות הפנויות ואת מספר היחידות המושאלות שעברו את משך ההשאלה המרבי.

השאלה נחשבת באיחור כאשר היחידה עדיין מושאלת בסוף היום הנתון ומספר הימים שעברו מיום ההשאלה גדול ממש ממשך ההשאלה המרבי.

אם מזהה הציוד אינו קיים, יש להחזיר שני ערכים של מינוס 1.

אין לשנות את המאגרים.

<div dir="ltr">

```python
equipment_status(equipment, loans, 1, 7)   # (2, 0)
equipment_status(equipment, loans, 1, 10)  # (2, 1)
equipment_status(equipment, loans, 2, 10)  # (1, 1)
equipment_status(equipment, loans, 2, 12)  # (0, 1)
equipment_status(equipment, loans, 3, 10)  # (1, 0)
equipment_status(equipment, loans, 9, 10)  # (-1, -1)
```

</div>

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def equipment_availability_report(equipment, loans, today):
```

</div>

הפונקציה מקבלת את שני המאגרים ואת היום הנבדק.

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span>.

הערך הראשון הוא מילון של שמות סוגי הציוד ומספר היחידות הפנויות מכל סוג.

הערך השני הוא רשימה של שמות סוגי הציוד שקיימת בהם לפחות יחידה אחת באיחור.

יש לשמור על סדר הופעת סוגי הציוד במאגר ברשימה השנייה.

יש לכלול במילון גם סוגים שאין מהם יחידות פנויות.

ניתן להניח ששמות סוגי הציוד ייחודיים.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את המאגרים.

### דוגמאות

<div dir="ltr">

```python
equipment_availability_report(equipment, loans, 10)
# ({"Laptop": 2, "Camera": 1, "Projector": 1}, ["Laptop", "Camera"])

equipment_availability_report(equipment, loans, 12)
# ({"Laptop": 2, "Camera": 0, "Projector": 1}, ["Laptop", "Camera"])

equipment_availability_report(equipment, [], 10)
# ({"Laptop": 4, "Camera": 2, "Projector": 1}, [])

equipment_availability_report([], [], 10)
# ({}, [])
```

</div>

---

[המבחן הקודם](exam_034.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_036.md) | [לפתרון המלא](solution_035.md)

</div>
