<div dir="rtl">

# מבחן דוגמה 059: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_058.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_060.md) | [לפתרון המלא](solution_059.md) | [רמזים ודרכי פתרון](guide_059.md)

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

## שאלה 1: רקורסיה וחישוב עליות מצטברות (20 נקודות)

נתונה רשימה של מספרים שלמים שאינם שליליים המייצגים גבהים לאורך מסלול.

<div dir="ltr">

```python
def total_ascent(numbers):
```

</div>

כתבו פונקציה רקורסיבית המחזירה את סכום כל העליות לאורך המסלול.

גובה ההתחלה לפני האיבר הראשון ברשימה הוא 0.

בכל מעבר מגובה קודם לגובה חדש יש להוסיף לסכום רק את ההפרש החיובי, אם קיימת עלייה.

ירידה או מעבר בין גבהים זהים אינם מוסיפים דבר.

### דוגמאות

<div dir="ltr">

```python
total_ascent([3, 5, 2, 6])
# 9

total_ascent([0, 4, 4, 1, 3])
# 6

total_ascent([5, 4, 3])
# 5

total_ascent([0, 0])
# 0

total_ascent([7])
# 7

total_ascent([])
# 0
```

</div>

### הנחיות לפתרון

- אין להשתמש בלולאות או בחיתוך רשימות.

- אין ליצור רשימת הפרשים חדשה.

- מותר להגדיר פונקציית עזר המקבלת את האינדקס הנוכחי והגובה הקודם.

- יש לבצע מעבר יחיד על הרשימה.

- אין לשנות את הרשימה.

פתרון שאינו רקורסיבי יקבל 0 נקודות.

---

## שאלה 2: מחרוזות והזזה מעגלית של מזהה (15 נקודות)

מערכת תקשורת מקבלת הוראת הזזה של שם מזהה.

ההוראה מורכבת ממילה באנגלית, נקודתיים ומספר שלם, שיכול להיות חיובי, שלילי או אפס.

<div dir="ltr">

```python
def decode_identifier_shift(text):
```

</div>

מילה תקינה מכילה לפחות אות אחת באנגלית, באותיות גדולות או קטנות.

המספר יכול להתחיל בסימן פלוס או מינוס, ואחריו חייבת להופיע לפחות ספרה אחת באנגלית.

מספר חיובי מציין הזזה מעגלית שמאלה של אותיות המילה, ומספר שלילי מציין הזזה מעגלית ימינה.

בכל הזזה שמאלה התו הראשון עובר לסוף המילה, ובכל הזזה ימינה התו האחרון עובר לתחילתה.

מספר ההזזות עשוי להיות גדול מאורך המילה.

יש לשמור על גודל האותיות המקורי.

אם ההוראה אינה תקינה, לרבות רווחים או נקודתיים נוספות, יש להחזיר <span dir="ltr"><code>None</code></span>.

### דוגמאות

<div dir="ltr">

```python
decode_identifier_shift("abcde:2")
# "cdeab"

decode_identifier_shift("abcde:-2")
# "deabc"

decode_identifier_shift("aBcD:+5")
# "BcDa"

decode_identifier_shift("XYZ:0")
# "XYZ"

decode_identifier_shift("A:100")
# "A"

decode_identifier_shift("ab:-")
# None

decode_identifier_shift("abc:2:3")
# None

decode_identifier_shift("a1:2")
# None

decode_identifier_shift("")
# None
```

</div>

אין לבצע לולאה שמספר החזרות שלה תלוי במספר ההזזות.

יש להשתמש בפעולות חשבון ובפונקציות המובנות של מחרוזות.

---

## שאלה 3: מטריצות ושחלוף במקום (35 נקודות)

נתונה מטריצה ריבועית של מספרים שלמים.

נדרש לשחלף את המטריצה כך שכל תא עובר למיקום שבו אינדקס השורה ואינדקס העמודה מתחלפים ביניהם.

על תאי האלכסון הראשי להישאר במקומם.

<div dir="ltr">

```python
matrix = [[2, 5, 3, 9], [1, 4, 8, 7], [2, 6, 1, 5], [9, 3, 4, 2]]
```

</div>

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def transpose_pair(matrix, row, col):
```

</div>

הפונקציה מקבלת מטריצה ריבועית ושני אינדקסים תקינים.

יש להחליף את ערך התא במיקום הנתון עם ערך התא הנמצא במיקום ההפוך ביחס לאלכסון הראשי.

כאשר שני האינדקסים זהים, אין לשנות דבר.

הפונקציה תחזיר ערך בוליאני המציין האם שני הערכים היו שונים זה מזה לפני ההחלפה.

אין ליצור עותק של המטריצה.

### דוגמאות

<div dir="ltr">

```python
matrix = [[1, 7], [3, 4]]
transpose_pair(matrix, 0, 1)  # True
# matrix = [[1, 3], [7, 4]]

transpose_pair(matrix, 0, 0)  # False
# matrix = [[1, 3], [7, 4]]

matrix = [[2, 5], [5, 8]]
transpose_pair(matrix, 1, 0)  # False
```

</div>

### סעיף ב (20 נקודות)

<div dir="ltr">

```python
def transpose_square_in_place(matrix):
```

</div>

יש לשחלף את המטריצה במקום באמצעות הפונקציה מסעיף א.

יש לבצע החלפה לכל זוג תאים פעם אחת בלבד, בלי להחזיר תאים למיקומם המקורי בעקבות החלפה נוספת.

הפונקציה תחזיר את מספר זוגות התאים שהכילו ערכים שונים ולכן השתנו בעקבות השחלוף.

ניתן להניח שהמטריצה ריבועית או ריקה.

אין ליצור מטריצה חדשה או רשימת עזר של כל התאים.

חובה להשתמש בפונקציה מסעיף א.

### דוגמאות

<div dir="ltr">

```python
matrix = [[2, 5, 3, 9], [1, 4, 8, 7], [2, 6, 1, 5], [9, 3, 4, 2]]
transpose_square_in_place(matrix)  # 5
# matrix = [[2, 1, 2, 9], [5, 4, 6, 3], [3, 8, 1, 4], [9, 7, 5, 2]]

matrix = [[1, 2], [2, 1]]
transpose_square_in_place(matrix)  # 0
# matrix = [[1, 2], [2, 1]]

matrix = [[1, 3], [4, 2]]
transpose_square_in_place(matrix)  # 1
# matrix = [[1, 4], [3, 2]]

matrix = [[7]]
transpose_square_in_place(matrix)  # 0
# matrix = [[7]]

matrix = []
transpose_square_in_place(matrix)  # 0
# matrix = []
```

</div>

---

## שאלה 4: מבני נתונים ובדיקת השלמת הדרכות (30 נקודות)

מערכת הדרכות מנהלת מאגר משתתפים, מאגר מפגשים ומאגר רישומי נוכחות.

לכל משתתף מזהה ייחודי, שם ושם קבוצה.

לכל מפגש מזהה ייחודי וערך בוליאני המציין אם הוא מפגש חובה.

כל רישום נוכחות מכיל מזהה משתתף ומזהה מפגש.

ייתכנו רישומים חוזרים לאותו משתתף ואותו מפגש, אך הם נחשבים כנוכחות אחת.

משתתף השלים את ההדרכה אם השתתף בכל מפגשי החובה.

ניתן להניח שכל המזהים ברישומי הנוכחות תקינים.

<div dir="ltr">

```python
participants = [
    {"id": 1, "name": "Dana", "group": "A"},
    {"id": 2, "name": "Avi", "group": "A"},
    {"id": 3, "name": "Noa", "group": "B"},
    {"id": 4, "name": "Eli", "group": "C"}
]

sessions = [
    {"id": 11, "required": True},
    {"id": 12, "required": False},
    {"id": 13, "required": True},
    {"id": 14, "required": True}
]

attendance = [
    {"person_id": 1, "session_id": 11},
    {"person_id": 1, "session_id": 13},
    {"person_id": 1, "session_id": 13},
    {"person_id": 2, "session_id": 11},
    {"person_id": 2, "session_id": 12},
    {"person_id": 3, "session_id": 11},
    {"person_id": 3, "session_id": 13},
    {"person_id": 3, "session_id": 14}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def missing_required_sessions(sessions, attendance, person_id):
```

</div>

יש להחזיר רשימת מזהי מפגשי החובה שבהם המשתתף לא נכח, לפי סדר הופעת המפגשים במאגר.

אין לכלול מפגשי רשות, גם כאשר המשתתף לא נכח בהם.

אם לא קיימים רישומי נוכחות עבור המזהה, יש להחזיר את כל מפגשי החובה.

אם לא חסרים מפגשי חובה, יש להחזיר רשימה ריקה.

אין לשנות את המאגרים.

<div dir="ltr">

```python
missing_required_sessions(sessions, attendance, 1)  # [14]
missing_required_sessions(sessions, attendance, 2)  # [13, 14]
missing_required_sessions(sessions, attendance, 3)  # []
missing_required_sessions(sessions, attendance, 4)  # [11, 13, 14]
missing_required_sessions(sessions, attendance, 9)  # [11, 13, 14]
```

</div>

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def group_training_completion(participants, sessions, attendance):
```

</div>

יש להחזיר מילון שבו כל מפתח הוא שם קבוצה והערך הוא מילון בעל שני שדות.

השדה <span dir="ltr"><code>complete</code></span> מכיל את מספר המשתתפים שהשלימו את כל מפגשי החובה.

השדה <span dir="ltr"><code>incomplete</code></span> מכיל רשימת שמות המשתתפים שלא השלימו את מפגשי החובה, לפי סדרם במאגר.

יש לכלול את כל הקבוצות המופיעות במאגר המשתתפים.

כאשר אין מפגשי חובה, כל המשתתפים נחשבים כמי שהשלימו את ההדרכה.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את המאגרים.

### דוגמאות

<div dir="ltr">

```python
group_training_completion(participants, sessions, attendance)
# {"A": {"complete": 0, "incomplete": ["Dana", "Avi"]}, "B": {"complete": 1, "incomplete": []}, "C": {"complete": 0, "incomplete": ["Eli"]}}

group_training_completion(participants, [], [])
# {"A": {"complete": 2, "incomplete": []}, "B": {"complete": 1, "incomplete": []}, "C": {"complete": 1, "incomplete": []}}

group_training_completion(participants, sessions, [])
# {"A": {"complete": 0, "incomplete": ["Dana", "Avi"]}, "B": {"complete": 0, "incomplete": ["Noa"]}, "C": {"complete": 0, "incomplete": ["Eli"]}}

group_training_completion([], sessions, attendance)
# {}
```

</div>

---

[המבחן הקודם](exam_058.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_060.md) | [לפתרון המלא](solution_059.md) | [רמזים ודרכי פתרון](guide_059.md)

</div>
