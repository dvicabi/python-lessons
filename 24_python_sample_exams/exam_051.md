<div dir="rtl">

# מבחן דוגמה 051: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_050.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_052.md) | [לפתרון המלא](solution_051.md) | [רמזים ודרכי פתרון](guide_051.md)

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

## שאלה 1: רקורסיה וחישוב פולינום (20 נקודות)

נתונה רשימת מקדמים של פולינום ומספר שלם המייצג את ערך המשתנה.

המקדמים מסודרים מהחזקה הגבוהה ביותר ועד המקדם החופשי.

לדוגמה, הרשימה הבאה מייצגת את הביטוי הנתון:

<div dir="ltr">

```python
# coefficients = [2, -3, 4]
# P(x) = 2*x**2 - 3*x + 4
```

</div>

<div dir="ltr">

```python
def evaluate_polynomial(coefficients, x):
```

</div>

כתבו פונקציה רקורסיבית המחזירה את ערך הפולינום עבור ערך המשתנה הנתון.

ניתן לחשב את הביטוי באמצעות כפל הערך המצטבר במשתנה והוספת המקדם הבא, לפי סדר המקדמים.

רשימה ריקה מייצגת את הפולינום שערכו 0.

ניתן להניח שכל המקדמים וערך המשתנה הם מספרים שלמים.

### דוגמאות

<div dir="ltr">

```python
evaluate_polynomial([2, -3, 4], 2)
# 6

evaluate_polynomial([1, 0, -1], 3)
# 8

evaluate_polynomial([4, -2], -2)
# -10

evaluate_polynomial([0, 5, 3], 0)
# 3

evaluate_polynomial([7], -4)
# 7

evaluate_polynomial([], 9)
# 0
```

</div>

עבור הביטוי הראשון מתקבל החישוב הבא:

<div dir="ltr">

```python
# ((2 * 2) - 3) * 2 + 4 = 6
```

</div>

### הנחיות לפתרון

- אין להשתמש בלולאות או בחיתוך רשימות.

- אין להשתמש בפעולת חזקה או בפונקציה מובנית לחישוב חזקה.

- מותר להגדיר פונקציית עזר המקבלת אינדקס וערך מצטבר.

- נדרש זמן ריצה ליניארי ביחס לאורך הרשימה.

פתרון שאינו רקורסיבי יקבל 0 נקודות.

---

## שאלה 2: מחרוזות ופענוח מספרים רומיים (15 נקודות)

מערכת מקבלת מספרים המיוצגים באמצעות ספרות רומיות.

לכל אות מוגדר הערך הבא:

<div dir="ltr">

```python
values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
```

</div>

<div dir="ltr">

```python
def roman_to_integer(text):
```

</div>

יש להחזיר את ערך המספר לפי הכלל הבא:

אם ערך האות הנוכחית קטן מערך האות שמיד אחריה, יש לחסר את ערך האות הנוכחית מהסכום.

אחרת יש להוסיף אותו לסכום.

האות האחרונה תמיד מתווספת לסכום.

ניתן להניח שהמחרוזת מייצגת מספר רומי תקין באותיות גדולות בלבד, או שהיא ריקה.

אין צורך לבדוק אם סדר האותיות הוא ייצוג רומי תקני.

עבור מחרוזת ריקה יש להחזיר 0.

### דוגמאות

<div dir="ltr">

```python
roman_to_integer("III")
# 3

roman_to_integer("IV")
# 4

roman_to_integer("IX")
# 9

roman_to_integer("XLII")
# 42

roman_to_integer("MCMXCIV")
# 1994

roman_to_integer("MMXXVI")
# 2026

roman_to_integer("")
# 0
```

</div>

מותר להשתמש במילון ובפונקציות המובנות של מחרוזות.

אין להשתמש בספרייה ייעודית להמרת מספרים רומיים.

---

## שאלה 3: מטריצות וחיפוש במידע ממוין (35 נקודות)

נתונה מטריצה מלבנית של מספרים שלמים.

הערכים בכל שורה מסודרים בסדר עולה ממש משמאל לימין.

הערכים בכל עמודה מסודרים בסדר עולה ממש מלמעלה למטה.

ניתן להניח גם שכל ערכי המטריצה שונים זה מזה.

<div dir="ltr">

```python
matrix = [[1, 4, 7, 11], [3, 5, 9, 13], [6, 8, 12, 15]]
```

</div>

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def search_sorted_matrix(matrix, target):
```

</div>

הפונקציה מקבלת מטריצה וערך שלם לחיפוש.

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span> המכיל את אינדקס השורה ואת אינדקס העמודה של הערך המבוקש.

אם הערך אינו קיים, יש להחזיר שני ערכים של מינוס 1.

יש להתחיל את החיפוש בפינה הימנית העליונה.

כאשר הערך בתא גדול מהיעד, אפשר לפסול את יתר העמודה שמתחת לתא.

כאשר הערך בתא קטן מהיעד, אפשר לפסול את יתר השורה שמשמאל לתא.

יש להתקדם תא אחד שמאלה או למטה לפי תוצאות ההשוואה.

אין לסרוק את המטריצה במלואה.

מספר הבדיקות לא יעלה על סכום מספר השורות ומספר העמודות.

אין לשנות את המטריצה.

### דוגמאות

<div dir="ltr">

```python
search_sorted_matrix(matrix, 1)  # (0, 0)
search_sorted_matrix(matrix, 9)  # (1, 2)
search_sorted_matrix(matrix, 15)  # (2, 3)
search_sorted_matrix(matrix, 10)  # (-1, -1)
search_sorted_matrix(matrix, -1)  # (-1, -1)
search_sorted_matrix(matrix, 6)  # (2, 0)
search_sorted_matrix([], 7)  # (-1, -1)
```

</div>

### סעיף ב (20 נקודות)

<div dir="ltr">

```python
def locate_requested_values(matrix, targets):
```

</div>

הפונקציה מקבלת מטריצה ורשימת מספרי יעד.

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span> הכולל רשימה של שלשות עבור כל היעדים שנמצאו ורשימה של כל היעדים שלא נמצאו.

כל שלשה תכיל את ערך היעד, אינדקס השורה ואינדקס העמודה, בסדר הזה.

יש לשמור על סדר היעדים המקורי בכל אחת מרשימות התוצאות, כולל מופעים חוזרים.

חובה להשתמש בפונקציה מסעיף א עבור כל יעד שונה לכל היותר פעם אחת.

מותר לשמור תוצאות חיפוש קודמות במילון.

אין לשנות את המטריצה או את רשימת היעדים.

### דוגמאות

<div dir="ltr">

```python
locate_requested_values(matrix, [9, 4, 10, 9, 15])
# ([(9, 1, 2), (4, 0, 1), (9, 1, 2), (15, 2, 3)], [10])

locate_requested_values(matrix, [-1, 2])
# ([], [-1, 2])

locate_requested_values(matrix, [11, 1, 8])
# ([(11, 0, 3), (1, 0, 0), (8, 2, 1)], [])

locate_requested_values(matrix, [])
# ([], [])

locate_requested_values([], [2, 2, 5])
# ([], [2, 2, 5])
```

</div>

---

## שאלה 4: מבני נתונים והתאמת שפות (30 נקודות)

מערכת תוכנה מחזיקה מאגר הודעות ומאגר תרגומים.

לכל הודעה מזהה ייחודי וכותרת ייחודית.

כל תרגום מכיל מזהה הודעה, קוד שפה וטקסט.

ניתן להניח שלכל צירוף של הודעה ושפה יש לכל היותר תרגום אחד ושכל מזהי ההודעות תקינים.

המשתמש מגדיר רשימת שפות מועדפות לפי סדר עדיפות.

<div dir="ltr">

```python
messages = [
    {"id": 1, "title": "Welcome"},
    {"id": 2, "title": "Help"},
    {"id": 3, "title": "Settings"},
    {"id": 4, "title": "Exit"}
]

translations = [
    {"message_id": 1, "language": "he", "text": "Welcome HE"},
    {"message_id": 1, "language": "en", "text": "Welcome EN"},
    {"message_id": 2, "language": "en", "text": "Help EN"},
    {"message_id": 2, "language": "fr", "text": "Help FR"},
    {"message_id": 3, "language": "fr", "text": "Settings FR"}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def preferred_translation(messages, translations, message_id, languages):
```

</div>

יש למצוא את התרגום הראשון המתאים לפי סדר השפות המועדפות.

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span> המכיל את קוד השפה שנבחר ואת טקסט התרגום.

אין לבחור שפה שאינה מופיעה ברשימת ההעדפות.

אם אין תרגום מתאים או שההודעה אינה קיימת, יש להחזיר <span dir="ltr"><code>None</code></span>.

אין לשנות את המאגרים.

<div dir="ltr">

```python
preferred_translation(messages, translations, 1, ["he", "en"])
# ("he", "Welcome HE")

preferred_translation(messages, translations, 2, ["he", "en"])
# ("en", "Help EN")

preferred_translation(messages, translations, 2, ["fr", "en"])
# ("fr", "Help FR")

preferred_translation(messages, translations, 3, ["he", "en"])
# None

preferred_translation(messages, translations, 9, ["en"])
# None

preferred_translation(messages, translations, 1, [])
# None
```

</div>

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def translation_coverage_report(messages, translations, languages):
```

</div>

יש להחזיר שלשה מסוג <span dir="ltr"><code>tuple</code></span>.

הערך הראשון הוא מילון של כותרות ההודעות שלהן נמצא תרגום מתאים וטקסט התרגום שנבחר.

הערך השני הוא רשימת כותרות ההודעות שלא נמצא להן תרגום מתאים, לפי סדר מאגר ההודעות.

הערך השלישי הוא מילון המציין כמה הודעות תורגמו לכל אחת מהשפות שנבחרו בפועל.

שפה שלא נבחרה עבור אף הודעה לא תופיע במילון הספירה.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את המאגרים או את רשימת השפות.

### דוגמאות

<div dir="ltr">

```python
translation_coverage_report(messages, translations, ["he", "en", "fr"])
# ({"Welcome": "Welcome HE", "Help": "Help EN", "Settings": "Settings FR"}, ["Exit"], {"he": 1, "en": 1, "fr": 1})

translation_coverage_report(messages, translations, ["fr", "en"])
# ({"Welcome": "Welcome EN", "Help": "Help FR", "Settings": "Settings FR"}, ["Exit"], {"en": 1, "fr": 2})

translation_coverage_report(messages, translations, ["en"])
# ({"Welcome": "Welcome EN", "Help": "Help EN"}, ["Settings", "Exit"], {"en": 2})

translation_coverage_report(messages, translations, [])
# ({}, ["Welcome", "Help", "Settings", "Exit"], {})

translation_coverage_report([], [], ["en"])
# ({}, [], {})
```

</div>

---

[המבחן הקודם](exam_050.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_052.md) | [לפתרון המלא](solution_051.md) | [רמזים ודרכי פתרון](guide_051.md)

</div>
