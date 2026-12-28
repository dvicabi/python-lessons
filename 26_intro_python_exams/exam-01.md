<div dir="rtl">

# מבוא לתכנות בפייתון · נוסח א

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-01) · [כל המבחנים](README.md) · [למדריך התרגול](guide-01.md) · [לפתרון המלא](solution-01.md) · [מבחן להדפסה](exam-01.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

**100 נקודות** · הקפידו על סדר השורות בפלט, על הזחות בקוד ועל שימוש בשמות הפונקציות הנתונים.

## חלק א · קריאת קוד והסבר · 30 נקודות

בחרו שתיים מתוך שאלות 1 עד 3. כל שאלה שווה 15 נקודות.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לרמזים ולתרגול](guide-01.md#q1) · [לפתרון השאלה](solution-01.md#q1)

<div dir="ltr">

```python
word = "tomato"
result = ""
i = 0

while i < len(word):
    if i % 2 == 0 or word[i] == "o":
        result += word[i].upper()
    else:
        result += "."
    i += 1

print(result)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לרמזים ולתרגול](guide-01.md#q2) · [לפתרון השאלה](solution-01.md#q2)

<div dir="ltr">

```python
values = [4, 8, 3, 5, 6, 1]
total = 0
marks = ""

for i, value in enumerate(values):
    if i % 2 == 1 and value >= 5:
        total += value
        marks += "H"
    elif value % 2 == 0:
        total -= value
        marks += "E"
    else:
        marks += "L"

print(total)
print(marks)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לרמזים ולתרגול](guide-01.md#q3) · [לפתרון השאלה](solution-01.md#q3)

<div dir="ltr">

```python
def select_values(numbers, limit):
    result = []
    for number in numbers:
        if number >= limit and number not in result:
            result.append(number)
    return result

data = [8, 2, 5, 8, 4, 7, 5]
answer = select_values(data, 5)
print(answer)
print(len(answer))
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת הפונקציה ואת הקשר בין ערך ההחזרה לפלט. (8 נקודות)

## חלק ב · שאלות רב־ברירה · 20 נקודות

בחרו שתיים מתוך שאלות 4 עד 6. בכל שאלה שבחרתם סמנו תשובה אחת בלבד. כל שאלה שווה 10 נקודות.

<a name="q4"></a>

### שאלה 4

[לרמזים ולתרגול](guide-01.md#q4) · [לפתרון השאלה](solution-01.md#q4)

המשתמש מקליד <code dir="ltr">12</code>. איזו שורה תשמור במשתנה <code dir="ltr">count</code> את המספר השלם 13?

**א.**

<div dir="ltr">

```python
count = input("Count: ") + "1"
```

</div>

**ב.**

<div dir="ltr">

```python
count = int(input("Count: ") + "1")
```

</div>

**ג.**

<div dir="ltr">

```python
count = int(input("Count: ")) + 1
```

</div>

**ד.**

<div dir="ltr">

```python
count = str(int(input("Count: ")) + 1)
```

</div>

<a name="q5"></a>

### שאלה 5

[לרמזים ולתרגול](guide-01.md#q5) · [לפתרון השאלה](solution-01.md#q5)

מה יודפס בשלוש שורות הפלט?

<div dir="ltr">

```python
text = "red  blue gold"
words = text.split()
print(words)
print(words[1])
print(len(words))
```

</div>

**א.**

<div dir="ltr">

```text
['red', 'blue', 'gold']
blue
3
```

</div>

**ב.**

<div dir="ltr">

```text
['red', 'blue', 'gold']
gold
3
```

</div>

**ג.**

<div dir="ltr">

```text
['red', 'blue', 'gold']
red
3
```

</div>

**ד.**

<div dir="ltr">

```text
['red', 'blue', 'gold']
blue
4
```

</div>

<a name="q6"></a>

### שאלה 6

[לרמזים ולתרגול](guide-01.md#q6) · [לפתרון השאלה](solution-01.md#q6)

מה תדפיס הלולאה?

<div dir="ltr">

```python
n = 3
while n <= 24:
    print(n)
    n *= 2
```

</div>

**א.**

<div dir="ltr">

```text
3
6
12
```

</div>

**ב.**

<div dir="ltr">

```text
6
12
24
48
```

</div>

**ג.**

<div dir="ltr">

```text
3
6
12
24
48
```

</div>

**ד.**

<div dir="ltr">

```text
3
6
12
24
```

</div>

## חלק ג · כתיבת קוד · 50 נקודות

<a name="q7"></a>

### שאלה 7 · הזמנת חדרי חזרות

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לרמזים ולתרגול](guide-01.md#q7) · [לפתרון השאלה](solution-01.md#q7)

ענו על כל חמשת הסעיפים בפייתון 3. השתמשו בחתימות הנתונות, בשמות ברורים ובהזחות נכונות. אין להשתמש במחלקות. אין צורך בקלט מהמשתמש.

אולפן משכיר חדרי חזרות לפי שעות. לכל להקה נשמר מספר השעות הכולל שהזמינה לחודש הקרוב. המילון מקשר בין שם הלהקה לבין מספר השעות שעדיין שמורות לה.

**מבנה הפעולה**

<div dir="ltr">

```text
[action, band, hours]
```

</div>

שם הלהקה הוא מחרוזת. ההזמנה והביטול הם בשעות שלמות. לדוגמה, להקת <code dir="ltr">Echo</code> הזמינה 6 שעות וביטלה 2 מהן.

<div dir="ltr">

```python
["book", "Echo", 6]
["cancel", "Echo", 2]
```

</div>

<a name="q7a"></a>

### סעיף א · בדיקת תקינות של פעולה · 10 נקודות

[לרמזים ולתרגול](guide-01.md#q7a) · [לפתרון הסעיף](solution-01.md#q7a)

<div dir="ltr">

```python
def valid_booking(entry):
```

</div>

כל פעולה היא רשימה. אם אורכה 3, שני השדות הראשונים הם מחרוזות והשלישי הוא מספר שלם. אין צורך לבדוק טיפוסים או את תוכן השם.

החזירו <code dir="ltr">True</code> רק אם ברשימה יש בדיוק שלושה איברים, סוג הפעולה הוא <code dir="ltr">&quot;book&quot;</code> או <code dir="ltr">&quot;cancel&quot;</code> והערך השלישי גדול מ־0. בכל מקרה אחר החזירו <code dir="ltr">False</code>. בשלב זה אין לבדוק את מצב המילון.

**דוגמאות לערכי החזרה**

<div dir="ltr">

```python
valid_booking(["book", "Echo", 6])          # True
valid_booking(["cancel", "Echo", 2])        # True
valid_booking(["book", "Echo"])             # False
valid_booking(["cancel", "Echo", 2, 1])     # False
valid_booking(["other", "Echo", 4])         # False
valid_booking(["book", "Echo", 0])          # False
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לרמזים ולתרגול](guide-01.md#q7b) · [לפתרון הסעיף](solution-01.md#q7b)

<div dir="ltr">

```python
def update_hours(bookings, entry):
```

</div>

הפונקציה מקבלת מילון ופעולה שעברה את הבדיקה בסעיף א. אם הפעולה בוצעה, עדכנו את המילון שהתקבל והחזירו <code dir="ltr">True</code>. אם אי אפשר לבצעה, השאירו אותו ללא שינוי והחזירו <code dir="ltr">False</code>.

<code dir="ltr">&quot;book&quot;</code> · הוסיפו את מספר השעות להזמנה הקיימת. אם הלהקה עדיין אינה במילון, צרו עבורה רשומה עם מספר השעות שביקשה.

<code dir="ltr">&quot;cancel&quot;</code> · הפחיתו את השעות רק אם הלהקה קיימת והזמינה לפחות את מספר השעות שביקשה לבטל. בביטול מלא השאירו את הלהקה במילון עם הערך 0.

**שלוש פעולות שמתבצעות ברצף על אותו מילון**

<div dir="ltr">

```python
bookings = {"Echo": 6}
update_hours(bookings, ["book", "Echo", 2])  # True   bookings = {"Echo": 8}
update_hours(bookings, ["cancel", "Echo", 9])  # False  bookings = {"Echo": 8}
update_hours(bookings, ["cancel", "Echo", 8])  # True   bookings = {"Echo": 0}
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לרמזים ולתרגול](guide-01.md#q7c) · [לפתרון הסעיף](solution-01.md#q7c)

<div dir="ltr">

```python
def process_bookings(entries):
```

</div>

צרו מילון ריק ועברו על הפעולות לפי הסדר. בדקו כל פעולה באמצעות <code dir="ltr">valid_booking</code> והעבירו רק פעולות תקינות אל <code dir="ltr">update_hours</code>. המשיכו גם אחרי פעולה שנכשלה. החזירו את המילון הסופי.

<div dir="ltr">

```python
entries = [
    ["book", "Echo", 6],
    ["book", "Wave", 3],
    ["hold", "Echo", 2],
    ["cancel", "Wave", 5],
    ["cancel", "Echo", 2]
]
process_bookings(entries)  # {"Echo": 4, "Wave": 3}
```

</div>

הפעולה <code dir="ltr">hold</code> אינה מוכרת. אי אפשר לבטל 5 שעות ללהקת <code dir="ltr">Wave</code>, אבל הביטול הבא עבור <code dir="ltr">Echo</code> מתבצע.

<a name="q7d"></a>

### סעיף ד · להקות קבועות · 10 נקודות

[לרמזים ולתרגול](guide-01.md#q7d) · [לפתרון הסעיף](solution-01.md#q7d)

<div dir="ltr">

```python
def regular_bands(bookings, minimum):
```

</div>

החזירו רשימה של שמות הלהקות שהזמינו לפחות <code dir="ltr">minimum</code> שעות. גם להקה שמספר השעות שלה שווה לסף נכללת ברשימה.

אין לשנות את המילון. סדר השמות ברשימה אינו חשוב. אם אין התאמות, החזירו רשימה ריקה.

<div dir="ltr">

```python
regular_bands({"Echo": 6, "Wave": 2, "Luna": 4}, 4)
# ["Echo", "Luna"]
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לרמזים ולתרגול](guide-01.md#q7e) · [לפתרון הסעיף](solution-01.md#q7e)

הגדירו את הרשימה הבאה. קראו ל־<code dir="ltr">process_bookings</code> והדפיסו את המילון שהוחזר. לאחר מכן קראו ל־<code dir="ltr">regular_bands</code> עם אותו מילון ועם <code dir="ltr">minimum = 4</code> והדפיסו את הרשימה שהוחזרה.

<div dir="ltr">

```python
entries = [
    ["book", "Luna", 5],
    ["book", "Wave", 3],
    ["cancel", "Luna", 2],
    ["book", "Echo", 7],
    ["cancel", "Wave", 4],
    ["book", "Wave", 1]
]
```

</div>

**בהצלחה!**

[כל המבחנים](README.md) · [למדריך התרגול](guide-01.md) · [לפתרון המלא](solution-01.md) · [מבחן להדפסה](exam-01.pdf)

</div>
