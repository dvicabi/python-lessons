<div dir="rtl">

# מבחן דוגמה 044: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_043.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_045.md) | [לפתרון המלא](solution_044.md) | [רמזים ודרכי פתרון](guide_044.md)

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

נתונה מחרוזת ותו אחד.

כתבו פונקציה רקורסיבית המחזירה מחרוזת חדשה שבה כל המופעים של התו המבוקש מופיעים בסוף המחרוזת.

<div dir="ltr">

```python
def move_character_to_end(text, char):
```

</div>

יש לשמור על סדר הופעתם המקורי של יתר התווים ועל מספר המופעים של התו המבוקש.

ההשוואה בין התווים מדויקת, כולל גודל האותיות.

ניתן להניח שהפרמטר השני מכיל תו אחד בדיוק.

### דוגמאות

<div dir="ltr">

```python
move_character_to_end("banana", "a")
# "bnnaaa"

move_character_to_end("xaxbxc", "x")
# "abcxxx"

move_character_to_end("AaAa", "a")
# "AAaa"

move_character_to_end("hello", "z")
# "hello"

move_character_to_end("777", "7")
# "777"

move_character_to_end("", "a")
# ""
```

</div>

### הנחיות לפתרון

- אין להשתמש בלולאות, בחיתוך מחרוזות או בפונקציות ספירה והחלפה מובנות.

- אין ליצור רשימות או מילונים.

- מותר לחבר מחרוזות ולהגדיר פונקציות עזר רקורסיביות.

- מספר הקריאות הרקורסיביות יהיה לכל היותר ליניארי ביחס לאורך המחרוזת.

פתרון שאינו רקורסיבי יקבל 0 נקודות.

---

## שאלה 2: מחרוזות וחילוץ תווים ייחודיים (15 נקודות)

<div dir="ltr">

```python
def unique_letter_positions(text):
```

</div>

הפונקציה מקבלת טקסט ומחזירה רשימת זוגות מסוג tuple, המכילים אות באנגלית ואת האינדקס המקורי שלה.

יש לכלול רק אותיות המופיעות פעם אחת בטקסט, ללא תלות בגודל האותיות בעת הספירה.

יש לשמור על צורת האות המקורית ועל סדר הופעת האותיות בטקסט.

תווים שאינם אותיות באנגלית אינם נכללים בתוצאה אך משפיעים על האינדקסים.

### דוגמאות

<div dir="ltr">

```python
unique_letter_positions("aB!aC")
# [("B", 1), ("C", 4)]

unique_letter_positions("Data")
# [("D", 0), ("t", 2)]

unique_letter_positions("A a B b")
# []

unique_letter_positions("12-x_Y")
# [("x", 3), ("Y", 5)]

unique_letter_positions("")
# []
```

</div>

מותר להשתמש במילון ובפונקציות המובנות של מחרוזות.

---

## שאלה 3: רשימות ומקטעים מאוזנים (35 נקודות)

נתונה רשימה המכילה אפסים ואחדות בלבד.

מקטע מאוזן הוא רצף לא ריק של איברים סמוכים הכולל מספר זהה של אפסים ואחדות.

<div dir="ltr">

```python
numbers = [1, 1, 0, 1, 0, 0, 1]
```

</div>

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def longest_balanced_from(numbers, start):
```

</div>

יש להחזיר את אורך המקטע המאוזן הארוך ביותר המתחיל בדיוק באינדקס הנתון, כולל האיבר הראשון.

אם אין מקטע מתאים, יש להחזיר 0.

ניתן להניח שהאינדקס תקין.

יש לבצע מעבר אחד בלבד מהאינדקס הנתון ועד סוף הרשימה.

אין לשנות את הרשימה.

### דוגמאות

<div dir="ltr">

```python
longest_balanced_from(numbers, 0)  # 6
longest_balanced_from(numbers, 1)  # 6
longest_balanced_from(numbers, 2)  # 2
longest_balanced_from(numbers, 6)  # 0
longest_balanced_from([1, 1, 1], 0)  # 0
```

</div>

### סעיף ב (20 נקודות)

<div dir="ltr">

```python
def longest_balanced_segment(numbers):
```

</div>

יש להחזיר זוג מסוג tuple הכולל את אינדקס ההתחלה ואת האורך של המקטע המאוזן הארוך ביותר.

במקרה של שוויון יש לבחור את אינדקס ההתחלה הקטן ביותר.

אם אין מקטע מאוזן, יש להחזיר מינוס 1 ואת המספר 0.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את הרשימה.

נדרש זמן ריצה שאינו עולה על סדר גודל ריבועי.

### דוגמאות

<div dir="ltr">

```python
longest_balanced_segment([1, 1, 0, 1, 0, 0, 1])
# (0, 6)

longest_balanced_segment([1, 0, 1, 0])
# (0, 4)

longest_balanced_segment([1, 1, 0, 1])
# (1, 2)

longest_balanced_segment([0, 0, 0])
# (-1, 0)

longest_balanced_segment([])
# (-1, 0)
```

</div>

---

## שאלה 4: מבני נתונים וניתוח סקרים (30 נקודות)

מערכת סקרים מנהלת מאגר שאלות ומאגר תשובות.

לכל שאלה מזהה ייחודי, כותרת ורשימת אפשרויות תשובה ייחודיות.

לכל רשומת תשובה מזהה שאלה, מזהה משתתף ותשובה.

משתתף רשאי לעדכן את תשובתו מספר פעמים.

התשובה התקינה האחרונה שלו לכל שאלה היא הקובעת.

תשובה שאינה בין האפשרויות אינה מבטלת תשובה תקינה קודמת.

ניתן להניח שמזהי השאלות ברשומות התשובות תקינים.

<div dir="ltr">

```python
questions = [
    {"id": 1, "title": "Language", "options": ["Python", "Java", "C"]},
    {"id": 2, "title": "Format", "options": ["Online", "Class"]},
    {"id": 3, "title": "Time", "options": ["Morning", "Evening"]}
]

answers = [
    {"question_id": 1, "user_id": 10, "answer": "Java"},
    {"question_id": 1, "user_id": 11, "answer": "Python"},
    {"question_id": 1, "user_id": 10, "answer": "Python"},
    {"question_id": 1, "user_id": 10, "answer": "Other"},
    {"question_id": 1, "user_id": 12, "answer": "C"},
    {"question_id": 2, "user_id": 10, "answer": "Online"},
    {"question_id": 2, "user_id": 11, "answer": "Class"}
]
```

</div>

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def question_answer_counts(questions, answers, question_id):
```

</div>

יש להחזיר מילון של כל אפשרויות התשובה לשאלה ומספר המשתתפים שבחרו בהן לפי תשובתם התקינה האחרונה.

יש לכלול אפשרויות שלא נבחרו.

אם השאלה אינה קיימת, יש להחזיר מילון ריק.

אין לשנות את המאגרים.

<div dir="ltr">

```python
question_answer_counts(questions, answers, 1)
# {"Python": 2, "Java": 0, "C": 1}

question_answer_counts(questions, answers, 2)
# {"Online": 1, "Class": 1}

question_answer_counts(questions, answers, 3)
# {"Morning": 0, "Evening": 0}

question_answer_counts(questions, answers, 9)
# {}
```

</div>

### סעיף ב (15 נקודות)

<div dir="ltr">

```python
def survey_leaders(questions, answers):
```

</div>

יש להחזיר מילון שבו המפתח הוא מזהה שאלה והערך הוא זוג המכיל רשימת האפשרויות שקיבלו את מספר התשובות הגדול ביותר ואת מספר המשתתפים הכולל שענו תשובה תקינה לשאלה.

במקרה של שוויון יש להחזיר את האפשרויות המובילות לפי סדרן במאגר השאלות.

כאשר אין תשובות תקינות לשאלה, יש להחזיר רשימה ריקה ומספר 0.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את המאגרים.

### דוגמאות

<div dir="ltr">

```python
survey_leaders(questions, answers)
# {1: (["Python"], 3), 2: (["Online", "Class"], 2), 3: ([], 0)}

survey_leaders(questions, [])
# {1: ([], 0), 2: ([], 0), 3: ([], 0)}

survey_leaders([], [])
# {}
```

</div>

---

[המבחן הקודם](exam_043.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_045.md) | [לפתרון המלא](solution_044.md) | [רמזים ודרכי פתרון](guide_044.md)

</div>
