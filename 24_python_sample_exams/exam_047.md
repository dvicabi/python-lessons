<div dir="rtl">

# מבחן דוגמה 047: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_046.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_048.md) | [לפתרון המלא](solution_047.md) | [רמזים ודרכי פתרון](guide_047.md)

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

## שאלה 1: רקורסיה וזוגיות מתחלפת (20 נקודות)

<div dir="ltr">

```python
def has_alternating_parity(numbers):
```

</div>

הפונקציה מקבלת רשימת מספרים שלמים ומחזירה ערך בוליאני המציין אם זוגיות האיברים מתחלפת לכל אורך הרשימה.

כל זוג איברים סמוכים חייב לכלול מספר זוגי אחד ומספר אי זוגי אחד.

מספרים שליליים נבדקים לפי זוגיותם הרגילה, ואפס הוא מספר זוגי.

רשימה ריקה ורשימה בעלת איבר אחד עומדות בתנאי.

### דוגמאות

<div dir="ltr">

```python
has_alternating_parity([2, 3, 4, 7, 0])
# True

has_alternating_parity([-3, -2, 5, -4])
# True

has_alternating_parity([1, 3, 2])
# False

has_alternating_parity([0, 2])
# False

has_alternating_parity([7])
# True

has_alternating_parity([])
# True
```

</div>

### הנחיות לפתרון

- אין להשתמש בלולאות או בחיתוך רשימות.

- אין ליצור רשימת זוגיות נוספת.

- מותר להגדיר פונקציית עזר המקבלת אינדקס.

- יש לבדוק כל זוג איברים סמוכים פעם אחת לכל היותר.

- אין לשנות את הרשימה.

פתרון שאינו רקורסיבי יקבל 0 נקודות.

---

## שאלה 2: מחרוזות והתאמת תבנית מילים (15 נקודות)

מערכת ניתוח טקסט משווה רצף מילים לתבנית אותיות.

כל אות בתבנית מייצגת מילה אחת.

כל המופעים של אותה אות חייבים לייצג אותה מילה, ואותיות שונות חייבות לייצג מילים שונות.

<div dir="ltr">

```python
def matches_word_pattern(pattern, text):
```

</div>

התבנית מכילה אותיות קטנות באנגלית בלבד.

הטקסט מכיל מילים המופרדות ברווח אחד או יותר.

בעת השוואת מילים אין להתחשב בגודל האותיות, אך סימני פיסוק נחשבים לחלק מהמילה.

יש לוודא שמספר האותיות בתבנית שווה למספר המילים בטקסט.

תבנית ריקה מתאימה לטקסט שאין בו מילים.

### דוגמאות

<div dir="ltr">

```python
matches_word_pattern("abba", "dog cat CAT Dog")
# True

matches_word_pattern("abba", "dog cat cat fish")
# False

matches_word_pattern("ab", "same same")
# False

matches_word_pattern("aaa", "red RED red")
# True

matches_word_pattern("abc", "one two")
# False

matches_word_pattern("", "   ")
# True

matches_word_pattern("a", "")
# False
```

</div>

מותר להשתמש במילונים ובפונקציות המובנות של מחרוזות.

---

## שאלה 3: רשימות והסרת רצפים (35 נקודות)

נתונה רשימת מספרים שלמים.

רצף זהה הוא רצף מרבי של איברים סמוכים בעלי אותו ערך.

יש להסיר מהרשימה כל רצף זהה שאורכו גדול או שווה לאורך סף נתון.

<div dir="ltr">

```python
numbers = [4, 4, 1, 3, 3, 3, 1, 8, 8]
```

</div>

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def equal_run_end(numbers, start):
```

</div>

הפונקציה מקבלת רשימה ואינדקס התחלה תקין.

יש להחזיר את האינדקס האחרון ברצף האיברים הזהים המתחיל באינדקס הנתון.

יש לעצור בסוף הרשימה או לפני האיבר הראשון בעל ערך שונה.

אין לשנות את הרשימה.

### דוגמאות

<div dir="ltr">

```python
equal_run_end(numbers, 0)  # 1
equal_run_end(numbers, 1)  # 1
equal_run_end(numbers, 2)  # 2
equal_run_end(numbers, 3)  # 5
equal_run_end(numbers, 5)  # 5
equal_run_end(numbers, 6)  # 6
equal_run_end(numbers, 7)  # 8
equal_run_end(numbers, 8)  # 8
```

</div>

### סעיף ב (20 נקודות)

<div dir="ltr">

```python
def remove_long_runs(numbers, minimum_length):
```

</div>

יש לעדכן את הרשימה המקורית ולהסיר את כל הרצפים שאורכם לפחות אורך הסף.

ההחלטה אילו רצפים להסיר מתקבלת לפי הרצפים ברשימה המקורית בלבד.

אם בעקבות ההסרה נוצר רצף חדש, אין להסיר אותו באותה קריאה.

יש לשמור על סדר כל האיברים שלא הוסרו.

הפונקציה תחזיר את מספר האיברים הכולל שהוסרו.

ניתן להניח שאורך הסף חיובי.

חובה להשתמש בפונקציה מסעיף א.

אין ליצור רשימת תוצאה חדשה.

מותר לדחוס את האיברים הנשארים לתחילת הרשימה ולאחר מכן למחוק את החלק העודף.

### דוגמאות

<div dir="ltr">

```python
numbers = [4, 4, 1, 3, 3, 3, 1, 8, 8]
remove_long_runs(numbers, 2)  # 7
# numbers = [1, 1]

numbers = [1, 1, 2, 2, 2, 1, 1]
remove_long_runs(numbers, 3)  # 3
# numbers = [1, 1, 1, 1]

numbers = [5, 5, 5]
remove_long_runs(numbers, 4)  # 0
# numbers = [5, 5, 5]

numbers = [0, -2, 0]
remove_long_runs(numbers, 1)  # 3
# numbers = []

numbers = []
remove_long_runs(numbers, 2)  # 0
# numbers = []
```

</div>

---

## שאלה 4: מבני נתונים וסינון תפריטים (30 נקודות)

מערכת תפריטים מנהלת מאגר מרכיבים ומאגר מנות.

לכל מרכיב מזהה ייחודי, שם ורשימת תגיות.

לכל מנה מזהה ייחודי, שם, רשימת מזהי מרכיבים ומחיר.

לצורך התרגיל תגית יכולה לייצג מרכיב שהלקוח מעוניין להימנע ממנו.

ניתן להניח שכל מזהי המרכיבים במנות תקינים ושמחירי המנות אינם שליליים.

<div dir="ltr">

```python
ingredients = [
    {"id": 1, "name": "Bread", "tags": ["gluten"]},
    {"id": 2, "name": "Cheese", "tags": ["milk"]},
    {"id": 3, "name": "Tomato", "tags": []},
    {"id": 4, "name": "Pesto", "tags": ["nuts", "milk"]}
]

dishes = [
    {"id": 11, "name": "Toast", "ingredients": [1, 2], "price": 20},
    {"id": 12, "name": "Salad", "ingredients": [3], "price": 18},
    {"id": 13, "name": "Pasta", "ingredients": [1, 3, 4], "price": 30},
    {"id": 14, "name": "Plate", "ingredients": [2, 3], "price": 18}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def dish_conflicts(ingredients, dishes, dish_id, forbidden_tags):
```

</div>

הפונקציה מקבלת את שני המאגרים, מזהה מנה ורשימת תגיות אסורות.

יש להחזיר את כל התגיות האסורות המופיעות בלפחות אחד ממרכיבי המנה.

יש להסיר כפילויות ולשמור על סדר הופעת התגיות ברשימת התגיות האסורות.

אם המנה אינה קיימת, יש להחזיר None.

אם אין תגיות אסורות במנה, יש להחזיר רשימה ריקה.

אין לשנות את המאגרים.

<div dir="ltr">

```python
dish_conflicts(ingredients, dishes, 11, ["milk"])
# ["milk"]

dish_conflicts(ingredients, dishes, 13, ["nuts", "milk", "nuts"])
# ["nuts", "milk"]

dish_conflicts(ingredients, dishes, 12, ["gluten", "milk"])
# []

dish_conflicts(ingredients, dishes, 99, ["milk"])
# None
```

</div>

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def filtered_menu(ingredients, dishes, forbidden_tags, max_price):
```

</div>

יש להחזיר זוג מסוג tuple המכיל רשימת שמות כל המנות שאין בהן תגיות אסורות ושמחירן אינו עולה על המחיר המרבי, ואת סכום מחיריהן הכולל.

יש לשמור על סדר הופעת המנות במאגר.

אם אין מנות מתאימות, יש להחזיר רשימה ריקה ואת המספר 0.

ניתן להניח שהמחיר המרבי אינו שלילי.

חובה להשתמש בפונקציה מסעיף א.

אין לשנות את המאגרים.

### דוגמאות

<div dir="ltr">

```python
filtered_menu(ingredients, dishes, ["milk"], 30)
# (["Salad"], 18)

filtered_menu(ingredients, dishes, ["gluten"], 20)
# (["Salad", "Plate"], 36)

filtered_menu(ingredients, dishes, [], 18)
# (["Salad", "Plate"], 36)

filtered_menu(ingredients, dishes, ["milk", "gluten"], 10)
# ([], 0)
```

</div>

---

[המבחן הקודם](exam_046.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_048.md) | [לפתרון המלא](solution_047.md) | [רמזים ודרכי פתרון](guide_047.md)

</div>
