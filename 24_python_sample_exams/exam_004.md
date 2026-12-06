<div dir="rtl">

# מבחן דוגמה 004: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_003.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_005.md) | [לפתרון המלא](solution_004.md) | [רמזים ודרכי פתרון](guide_004.md)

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
def number_of_instances(number_list, num):
```

</div>

הפונקציה מקבלת רשימת מספרים ומספר, ומחזירה כמה פעמים המספר מופיע ברשימה.

<div dir="ltr">

```python
number_of_instances([2, 7, 4, 2, 8, 9, 2, 3, 1], 2)  # 3
number_of_instances([], 2)                           # 0
number_of_instances([2, 7, 4, 2, 8, 9, 2, 3, 1], 5)  # 0
```

</div>

### הנחיות לפתרון

- מותר ורצוי לכתוב פונקציות עזר רקורסיביות.

- פתרון שאינו רקורסיבי או הכולל לולאות יקבל 0.

- הפתרון צריך להתאים לכל אורך רשימה.

- נדרש זמן ריצה <span dir="ltr"><code>O(n)</code></span> או טוב יותר.

  פתרון רקורסיבי פחות יעיל יקבל עד 50% מניקוד השאלה.

---

## שאלה 2: מחרוזות (15 נקודות)

<div dir="ltr">

```python
def format_code_blocks(text):
```

</div>

הפונקציה מקבלת טקסט המכיל קטעי קוד בפייתון ובלוקים של הערות.

בלוק הערות מתחיל בשורה המתחילה בשלושה גרשים בודדים (<span dir="ltr"><code>'''</code></span>) ומסתיים בשורה שהיא שלושה גרשים בודדים.

כל הטקסט מחוץ לבלוקים אלו הוא קוד.

יש להחזיר טקסט מעובד על פי הכללים הבאים:

- כל שורת קוד תתחיל בארבעה רווחים.

- אם קיימת הערה באמצע שורת קוד שמתחילה בסימן <span dir="ltr"><code>#</code></span>, יש להעתיק את השורה ללא ההערה וללא הסימן <span dir="ltr"><code>#</code></span>.

- כל המחרוזות בקוד המוקפות בגרשיים כפולים יהפכו לאותיות גדולות.

  ניתן להניח שבכל שורה לכל היותר חלק אחד המוקף בגרשיים כפולים.

- כל בלוק הערות יועתק כפי שהוא.

כדי להעביר טקסט המכיל גם גרשיים וגם גרשים בודדים, ניתן לעטוף אותו בשלושה גרשיים כפולים.

### דוגמה 1

<div dir="ltr">

```python
test_text = """'''
This is a comment block
Multiple lines
'''
x = "hello" # this is a comment
y = 'world'
print(x + " " + y)
'''
Another comment block
'''
z = "python"
"""

print(format_code_blocks(test_text))
```

</div>

פלט לדוגמה:

<div dir="ltr">

```text
'''
This is a comment block
Multiple lines
'''
    x = "HELLO"
    y = 'world'
    print(x + " " + y)
'''
Another comment block
'''
    z = "PYTHON"
```

</div>

### דוגמה 2

<div dir="ltr">

```python
test_text = """'hello' you! "I love you" """
print(format_code_blocks(test_text))
```

</div>

<div dir="ltr">

```text
    'hello' you! "I LOVE YOU"
```

</div>

**שימו לב:** יש להמיר את האותיות לאותיות גדולות מבלי להוסיף רווחים בתוך המחרוזת.

---

## שאלה 3: מטריצות (35 נקודות)

### סעיף א (17 נקודות)

<div dir="ltr">

```python
def get_sum_bounded_segment(the_lists, start_row, start_col, end_row, end_col):
```

</div>

הפונקציה מקבלת רשימת רשימות של מספרים שלמים, אינדקס שורה ועמודה של תחילת טווח ואינדקס שורה ועמודה של סופו.

יש להחזיר את סכום האיברים שבין שני המיקומים בסריקה רציפה לפי סדר השורות, ללא שני קצות הטווח.

<div dir="ltr">

```python
the_lists = [
    [1, 2, 0],
    [3, 0, 3, 5, 2],
    [1, 3, 0, 0]
]
```

</div>

<div dir="ltr">

```python
get_sum_bounded_segment(the_lists, 0, 2, 1, 1)  # 3
get_sum_bounded_segment(the_lists, 1, 2, 2, 2)  # 11
get_sum_bounded_segment(the_lists, 2, 2, 2, 3)  # 0
```

</div>

בדוגמה השנייה סוכמים רק את האיברים שבין הקצוות.

<div dir="ltr">

```text
5 + 2 + 1 + 3 = 11
```

</div>

יש להשתמש בחתימת הפונקציה המלאה.

### סעיף ב (18 נקודות)

סדרת תאים היא סדרה רציפה התחומה בין שני תאים שערכם 0.

הרצף ממשיך גם מתחילת השורה הבאה לאחר סיום השורה הנוכחית.

בנתונים שלעיל קיימים שלושה טווחים אפשריים:

<div dir="ltr">

```text
(0, 2) -> (1, 1)
(1, 1) -> (2, 2)
(2, 2) -> (2, 3)
```

</div>

הטווח השלישי הוא סדרה ריקה.

<div dir="ltr">

```python
def sum_all_bounded_segments(the_lists):
```

</div>

הפונקציה מקבלת רשימת רשימות של מספרים שלמים ומחזירה את סכום כל סדרות התאים המוקפות ב־0, כאשר כל 0 יכול להיות קצה של סדרה אחת בלבד.

בדוגמה יוחזר 3.

נלקחת הסדרה הראשונה ולאחריה הסדרה השלישית, כדי שכל אפס ישמש פעם אחת בלבד.

חובה להשתמש בפונקציה מסעיף א.

ניתן להניח שהיא קיימת אם לא הצלחתם לממש אותה.

---

## שאלה 4: מבני נתונים (30 נקודות)

נתונים שני מאגרי מסעדות ומנות:

<div dir="ltr">

```python
dishes = [
    dict(dish_id=101, name="Caesar Salad", category="starter", price=45),
    dict(dish_id=102, name="Beef Burger", category="main", price=75),
    dict(dish_id=103, name="Tiramisu", category="dessert", price=35),
    dict(dish_id=104, name="Vanilla Ice Cream", category="dessert", price=27)
]

resturants = [
    {"name": "Downtown Kitchen", "city": "Tel Aviv", "menu": [101, 102, 104]},
    {"name": "Port Restaurant", "city": "Haifa", "menu": [102, 103]},
    {"name": "Beach Bistro", "city": "Herzliya", "menu": [101, 102, 103, 104]}
]
```

</div>

לכל מנה מזהה, שם, קטגוריה ומחיר.

לכל מסעדה שם, עיר ורשימת מזהי המנות שהיא מציעה.

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def most_expensive_resturant(resturants, dishes):
```

</div>

הפונקציה מקבלת רשימת מסעדות ורשימת מנות ומחזירה את שם המסעדה שממוצע מחירי המנות שלה הוא הגבוה ביותר.

במקרה של שוויון תוחזר המסעדה הראשונה ברשימה.

ממוצעי המחירים לפי מסעדה:

<div dir="ltr">

```text
Downtown Kitchen: 49
Port Restaurant: 55
Beach Bistro: 45.5
```

</div>

<div dir="ltr">

```python
most_expensive_resturant(resturants, dishes)  # "Port Restaurant"
```

</div>

### סעיף ב (15 נקודות)

<div dir="ltr">

```python
def how_many_dishes_from_category(resturants, dishes, category):
```

</div>

הפונקציה מקבלת רשימת מסעדות, רשימת מנות ושם קטגוריה ומחזירה מילון.

המפתח הוא שם מסעדה והערך הוא מספר המנות מהקטגוריה המבוקשת שהיא מגישה.

<div dir="ltr">

```python
# category = "dessert"
{"Downtown Kitchen": 1, "Port Restaurant": 1, "Beach Bistro": 2}

# category = "starter"
{"Downtown Kitchen": 1, "Port Restaurant": 0, "Beach Bistro": 1}
```

</div>

---

[המבחן הקודם](exam_003.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_005.md) | [לפתרון המלא](solution_004.md) | [רמזים ודרכי פתרון](guide_004.md)

</div>
