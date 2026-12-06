<div dir="rtl">

# מבחן דוגמה 054: פייתון

**נושא:** כתיבת קוד בפייתון

**רמה:** מתקדם

**מספר שאלות:** 4

**ניקוד:** 100 נקודות

[המבחן הקודם](exam_053.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_055.md) | [לפתרון המלא](solution_054.md) | [רמזים ודרכי פתרון](guide_054.md)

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

## שאלה 1: רקורסיה וחישוב אפסים בסוף עצרת (20 נקודות)

נתון מספר שלם שאינו שלילי.

עצרת של מספר היא מכפלת כל המספרים השלמים החיוביים מ־1 ועד המספר הנתון.

עצרת של 0 מוגדרת כ־1.

כתבו פונקציה רקורסיבית המחזירה את מספר האפסים המופיעים ברציפות בסוף הייצוג העשרוני של העצרת, מבלי לחשב את העצרת עצמה.

<div dir="ltr">

```python
def factorial_trailing_zeros(n):
```

</div>

כל אפס בסוף המספר נוצר מגורם של 10, המתקבל מכפל של 2 ו־5.

בעצרת מספר הגורמים של 2 מספיק כדי ליצור אפס עבור כל גורם של 5.

אפשר לחשב את מספר הגורמים של 5 על ידי חיבור מספר הכפולות של 5, מספר הכפולות של 25, מספר הכפולות של 125 וכן הלאה.

כפולה של 25 נספרת פעם נוספת משום שהיא מכילה לפחות שני גורמים של 5.

### דוגמאות

<div dir="ltr">

```python
factorial_trailing_zeros(0)
# 0

factorial_trailing_zeros(4)
# 0

factorial_trailing_zeros(5)
# 1

factorial_trailing_zeros(10)
# 2

factorial_trailing_zeros(24)
# 4

factorial_trailing_zeros(25)
# 6

factorial_trailing_zeros(100)
# 24

factorial_trailing_zeros(125)
# 31

factorial_trailing_zeros(1000)
# 249
```

</div>

עבור עצרת של 25 מתקבלות חמש כפולות של 5 וכפולה אחת של 25, ולכן יש שישה אפסים בסוף העצרת.

### הנחיות לפתרון

- אין להשתמש בלולאות.

- אין לחשב את העצרת או להמיר מספרים למחרוזות.

- יש להשתמש בחלוקה שלמה וברקורסיה.

- מותר להגדיר פונקציית עזר רקורסיבית.

- מספר הקריאות הרקורסיביות יהיה לכל היותר מסדר גודל לוגריתמי ביחס לערך הקלט עבור קלט גדול מ־1.

פתרון שאינו רקורסיבי יקבל 0 נקודות.

---

## שאלה 2: מחרוזות ופענוח ביטויים לוגיים (15 נקודות)

מערכת מקבלת ביטוי לוגי פשוט המכיל את הערכים 0 ו־1 ואת הפעולות הבאות:

<div dir="ltr">

```python
# AND: both values are 1
# OR: at least one value is 1
# XOR: exactly one value is 1
```

</div>

<div dir="ltr">

```python
def evaluate_boolean_text(text):
```

</div>

הביטוי בנוי מערכים ופעולות לסירוגין, מתחיל בערך ומסתיים בערך.

כל שני רכיבים סמוכים מופרדים ברווח אחד או יותר.

יש לחשב את הביטוי משמאל לימין, ללא קדימות בין הפעולות.

כל פעולה מתבצעת על התוצאה המצטברת ועל הערך הבא.

הפעולות חייבות להיכתב באותיות גדולות בדיוק כפי שהוגדרו.

אם הביטוי אינו תקין, לרבות ביטוי ריק, יש להחזיר <span dir="ltr"><code>None</code></span>.

אם הביטוי תקין, יש להחזיר ערך בוליאני המייצג את תוצאתו.

### דוגמאות

<div dir="ltr">

```python
evaluate_boolean_text("1 AND 0 OR 1")
# True

evaluate_boolean_text("1 OR 0 AND 0")
# False

evaluate_boolean_text("1 XOR 1 XOR 1")
# True

evaluate_boolean_text("0")
# False

evaluate_boolean_text("  1   AND   1  ")
# True

evaluate_boolean_text("1 and 0")
# None

evaluate_boolean_text("1 OR")
# None

evaluate_boolean_text("1 0")
# None

evaluate_boolean_text("")
# None

evaluate_boolean_text("2 XOR 1")
# None
```

</div>

אין להשתמש בפונקציות המעריכות ביטויים כמחרוזות קוד.

יש להשתמש באופן מתאים בפונקציות המובנות של מחרוזות.

---

## שאלה 3: רשימות וסימולציית בחירה מעגלית (35 נקודות)

נתונה רשימת משתתפים המסודרים במעגל.

כל משתתף מיוצג באמצעות אינדקס קבוע ברשימה.

בכל סיבוב סופרים מספר נתון של משתתפים פעילים, ומוציאים מהמעגל את המשתתף האחרון שנספר.

משתתף שהוצא מהמעגל אינו נספר בסיבובים הבאים.

### סעיף א (15 נקודות)

<div dir="ltr">

```python
def next_active_index(active, start, steps):
```

</div>

הפונקציה מקבלת רשימה בוליאנית המציינת אילו משתתפים עדיין פעילים, אינדקס התחלה ומספר צעדים חיובי.

יש להתחיל את הספירה באינדקס ההתחלה עצמו.

כל משתתף פעיל שנפגשים בו נספר, ומדלגים על משתתפים שאינם פעילים.

כאשר מגיעים לסוף הרשימה ממשיכים מתחילתה.

יש להחזיר את האינדקס של המשתתף הפעיל שנספר בצעד האחרון.

מותר לספור את אותו משתתף יותר מפעם אחת אם מספר הצעדים גדול ממספר המשתתפים הפעילים.

אם אין משתתפים פעילים, יש להחזיר מינוס 1.

ניתן להניח שאינדקס ההתחלה תקין כאשר הרשימה אינה ריקה.

אין לשנות את הרשימה.

### דוגמאות

<div dir="ltr">

```python
next_active_index([True, False, True, True], 0, 2)
# 2

next_active_index([True, False, True, True], 1, 1)
# 2

next_active_index([True, False, True, True], 3, 3)
# 2

next_active_index([False, True, False], 2, 8)
# 1

next_active_index([False, False], 0, 3)
# -1

next_active_index([], 0, 1)
# -1
```

</div>

### סעיף ב (20 נקודות)

<div dir="ltr">

```python
def circular_elimination_order(n, steps):
```

</div>

הפונקציה מקבלת מספר משתתפים שאינו שלילי ומספר צעדים חיובי.

בתחילת התהליך כל המשתתפים פעילים והספירה הראשונה מתחילה באינדקס 0.

לאחר בחירת משתתף יש לסמן אותו כלא פעיל.

הספירה הבאה מתחילה באינדקס שאחריו, תוך חזרה לתחילת הרשימה אם המשתתף שהוצא נמצא בסופה.

יש להמשיך עד שלא נותרו משתתפים פעילים.

הפונקציה תחזיר רשימה של אינדקסי המשתתפים לפי סדר הוצאתם מהמעגל.

חובה להשתמש בפונקציה מסעיף א בכל סיבוב.

אין למחוק איברים מרשימת הפעילות, משום שהאינדקסים המקוריים חייבים להישמר.

### דוגמאות

<div dir="ltr">

```python
circular_elimination_order(5, 2)
# [1, 3, 0, 4, 2]

circular_elimination_order(7, 3)
# [2, 5, 1, 6, 4, 0, 3]

circular_elimination_order(4, 1)
# [0, 1, 2, 3]

circular_elimination_order(3, 5)
# [1, 2, 0]

circular_elimination_order(1, 10)
# [0]

circular_elimination_order(0, 2)
# []
```

</div>

---

## שאלה 4: מבני נתונים וניהול החזרות מוצרים (30 נקודות)

מערכת מכירות מחזיקה מאגר קבלות, מאגר החזרות קודמות ורשימת בקשות החזרה חדשות.

לכל קבלה מזהה ייחודי, שם לקוח ורשימת מוצרים שנרכשו.

כל רשומת מוצר בקבלה מכילה מזהה מוצר, כמות שנרכשה ומחיר ליחידה ששולם במועד הרכישה.

מזהה מוצר מופיע לכל היותר פעם אחת באותה קבלה.

כל החזרה קודמת כוללת מזהה קבלה, מזהה מוצר וכמות שהוחזרה.

ניתן להניח שכל ההחזרות הקודמות תקינות ושסכומן אינו עולה על הכמות שנרכשה.

בקשת החזרה חדשה כוללת גם מזהה בקשה ייחודי.

כל הכמויות חיוביות והמחירים אינם שליליים.

<div dir="ltr">

```python
receipts = [
    {"id": 101, "customer": "Dana", "items": [{"product_id": 1, "quantity": 4, "unit_price": 12}, {"product_id": 2, "quantity": 2, "unit_price": 25}]},
    {"id": 102, "customer": "Avi", "items": [{"product_id": 1, "quantity": 1, "unit_price": 15}, {"product_id": 3, "quantity": 3, "unit_price": 10}]},
    {"id": 103, "customer": "Dana", "items": [{"product_id": 2, "quantity": 1, "unit_price": 30}]}
]

previous_returns = [
    {"receipt_id": 101, "product_id": 1, "quantity": 1},
    {"receipt_id": 102, "product_id": 3, "quantity": 2}
]

requests = [
    {"id": 201, "receipt_id": 101, "product_id": 1, "quantity": 2},
    {"id": 202, "receipt_id": 101, "product_id": 1, "quantity": 2},
    {"id": 203, "receipt_id": 102, "product_id": 3, "quantity": 1},
    {"id": 204, "receipt_id": 103, "product_id": 2, "quantity": 1},
    {"id": 205, "receipt_id": 999, "product_id": 1, "quantity": 1},
    {"id": 206, "receipt_id": 101, "product_id": 2, "quantity": 1},
    {"id": 207, "receipt_id": 102, "product_id": 2, "quantity": 1}
]
```

</div>

### סעיף א (13 נקודות)

<div dir="ltr">

```python
def calculate_return_refund(receipts, previous_returns, receipt_id, product_id, quantity):
```

</div>

יש לבדוק אם הקבלה והמוצר קיימים ואם הכמות המבוקשת אינה עולה על הכמות שנרכשה פחות הכמות שכבר הוחזרה.

אם הבקשה תקינה, יש להחזיר את סכום ההחזר לפי המחיר ליחידה בקבלה.

אם הבקשה אינה תקינה, יש להחזיר <span dir="ltr"><code>None</code></span>.

אין לשנות את המאגרים.

### דוגמאות

<div dir="ltr">

```python
calculate_return_refund(receipts, previous_returns, 101, 1, 3)
# 36

calculate_return_refund(receipts, previous_returns, 101, 1, 4)
# None

calculate_return_refund(receipts, previous_returns, 102, 3, 1)
# 10

calculate_return_refund(receipts, previous_returns, 102, 3, 2)
# None

calculate_return_refund(receipts, previous_returns, 103, 2, 1)
# 30

calculate_return_refund(receipts, previous_returns, 999, 1, 1)
# None

calculate_return_refund(receipts, previous_returns, 102, 2, 1)
# None
```

</div>

### סעיף ב (17 נקודות)

<div dir="ltr">

```python
def process_return_requests(receipts, previous_returns, requests):
```

</div>

יש לטפל בבקשות לפי סדר הופעתן ברשימה.

בקשה שאושרה חייבת להיחשב כהחזרה קודמת בעת בדיקת הבקשות הבאות.

בקשה שנדחתה אינה צורכת כמות מהמוצרים שניתן להחזיר.

יש להחזיר זוג מסוג <span dir="ltr"><code>tuple</code></span> הכולל מילון של שמות לקוחות וסכומי ההחזר שאושרו עבורם, ורשימה של מזהי הבקשות שנדחו.

יש לכלול במילון רק לקוחות שעבורם אושרה לפחות בקשה אחת.

יש לשמור על סדר הבקשות ברשימת הבקשות שנדחו.

חובה להשתמש בפונקציה מסעיף א.

מותר ליצור עותק של מאגר ההחזרות הקודמות לצורך הסימולציה.

אין לשנות את המאגרים המקוריים או את רשימת הבקשות.

### דוגמאות

<div dir="ltr">

```python
process_return_requests(receipts, previous_returns, requests)
# ({"Dana": 79, "Avi": 10}, [202, 205, 207])

process_return_requests(receipts, previous_returns, [requests[0], requests[1]])
# ({"Dana": 24}, [202])

process_return_requests(receipts, previous_returns, [])
# ({}, [])
```

</div>

---

[המבחן הקודם](exam_053.md) | [כל מבחני הדוגמה](README.md) | [המבחן הבא](exam_055.md) | [לפתרון המלא](solution_054.md) | [רמזים ודרכי פתרון](guide_054.md)

</div>
