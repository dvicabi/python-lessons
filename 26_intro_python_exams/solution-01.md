<div dir="rtl">

# פתרון מלא · מבוא לתכנות בפייתון · נוסח א

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-01) · [כל המבחנים](README.md) · [למבחן](exam-01.md) · [למדריך התרגול](guide-01.md) · [פתרון ומחוון להדפסה](solution-01.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

## חלק א · קריאת קוד והסבר

במבחן עונים על שתיים מתוך שלוש שאלות. בכל שאלה מקבלים עד 7 נקודות על הפלט ועד 8 נקודות על ההסבר.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לשאלה במבחן](exam-01.md#q1) · [לרמזים ולתרגול](guide-01.md#q1)

**א. הפלט**

<div dir="ltr">

```text
TOM.TO
```

</div>

**ב. מטרת הקוד**

התוכנית יוצרת מחרוזת באותו אורך. כל אות במיקום זוגי וכל מופע של <code dir="ltr">o</code> נכתבים באות גדולה. במקום כל תו אחר נכתבת נקודה.

**טבלת מעקב**

<div dir="ltr">

| i | word[i] | result |
| --- | --- | --- |
| `0` | `t` | `T` |
| `1` | `o` | `TO` |
| `2` | `m` | `TOM` |
| `3` | `a` | `TOM.` |
| `4` | `t` | `TOM.T` |
| `5` | `o` | `TOM.TO` |

</div>

האינדקס הראשון הוא 0. גם באינדקסים 1 ו־5 נשמרת האות, כי היא <code dir="ltr">o</code>.

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לשאלה במבחן](exam-01.md#q2) · [לרמזים ולתרגול](guide-01.md#q2)

**א. הפלט**

<div dir="ltr">

```text
3
EHLHEL
```

</div>

**ב. מטרת הקוד**

כל ערך של 5 ומעלה באינדקס אי־זוגי מתווסף לסכום ומסומן ב־<code dir="ltr">H</code>. מבין הנותרים, ערך זוגי מופחת ומסומן ב־<code dir="ltr">E</code>. השאר מסומנים ב־<code dir="ltr">L</code> ללא שינוי בסכום.

**טבלת מעקב**

<div dir="ltr">

| i | value | total | marks |
| --- | --- | --- | --- |
| `0` | `4` | `-4` | `E` |
| `1` | `8` | `4` | `EH` |
| `2` | `3` | `4` | `EHL` |
| `3` | `5` | `9` | `EHLH` |
| `4` | `6` | `3` | `EHLHE` |
| `5` | `1` | `3` | `EHLHEL` |

</div>

הערך 8 עומד בשני התנאים, אך רק הענף הראשון מתבצע. הסכומים בסוף הסבבים הם <code dir="ltr">-4, 4, 4, 9, 3, 3</code>.

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לשאלה במבחן](exam-01.md#q3) · [לרמזים ולתרגול](guide-01.md#q3)

**א. הפלט**

<div dir="ltr">

```text
[8, 5, 7]
3
```

</div>

**ב. מטרת הקוד**

הפונקציה מחזירה את המספרים שגדולים מהסף או שווים לו, פעם אחת לכל מספר ולפי סדר הופעתם הראשונה. הקוד מדפיס את הרשימה ואת אורכה.

**טבלת מעקב**

<div dir="ltr">

| number | result |
| --- | --- |
| `8` | `[8]` |
| `2` | `[8]` |
| `5` | `[8, 5]` |
| `8` | `[8, 5]` |
| `4` | `[8, 5]` |
| `7` | `[8, 5, 7]` |
| `5` | `[8, 5, 7]` |

</div>

גם 5 נכלל בתוצאה. ההופעות הנוספות של 8 ושל 5 אינן משנות אותה.

---

## חלק ב · שאלות רב־ברירה

**שאלה 4 · ג** | **שאלה 5 · א** | **שאלה 6 · ד**

<a name="q4"></a>

### שאלה 4 · תשובה ג

[לשאלה במבחן](exam-01.md#q4) · [לרמזים ולתרגול](guide-01.md#q4)

<div dir="ltr">

```python
count = int(input("Count: ")) + 1
```

</div>

תחילה ממירים את הקלט למספר שלם ואז מוסיפים 1. חיבור מחרוזות יוצר <code dir="ltr">&quot;121&quot;</code>, והמרה בסוף למחרוזת מחזירה <code dir="ltr">&quot;13&quot;</code> במקום מספר.

<a name="q5"></a>

### שאלה 5 · תשובה א

[לשאלה במבחן](exam-01.md#q5) · [לרמזים ולתרגול](guide-01.md#q5)

<div dir="ltr">

```text
['red', 'blue', 'gold']
blue
3
```

</div>

קריאה ל־<code dir="ltr">split()</code> ללא מפריד מתייחסת לרצף רווחים כאל הפרדה אחת. המילה השנייה נמצאת באינדקס 1 ויש שלוש מילים.

<a name="q6"></a>

### שאלה 6 · תשובה ד

[לשאלה במבחן](exam-01.md#q6) · [לרמזים ולתרגול](guide-01.md#q6)

<div dir="ltr">

```text
3
6
12
24
```

</div>

ההדפסה קודמת להכפלה. גם 24 מקיים את התנאי. אחרי ההכפלה הבאה מתקבל 48 והלולאה מסתיימת לפני ההדפסה.

---

<a name="q7"></a>

## חלק ג · שאלה 7 · הזמנת חדרי חזרות

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לשאלה במבחן](exam-01.md#q7) · [לרמזים ולתרגול](guide-01.md#q7)

<a name="q7a"></a>

### סעיף א · בדיקת תקינות · 10 נקודות

[לסעיף במבחן](exam-01.md#q7a) · [לרמזים ולתרגול](guide-01.md#q7a)

בודקים קודם את האורך כדי שפעולה חסרה לא תגרום לשגיאת אינדקס. במבנה <code dir="ltr">[action, band, hours]</code> סוג הפעולה נמצא באינדקס <code dir="ltr">0</code>. הערך באינדקס <code dir="ltr">2</code> חייב להיות חיובי.

<div dir="ltr">

```python
def valid_booking(entry):
    if len(entry) != 3:
        return False
    action = entry[0]
    return action in ["book", "cancel"] and entry[2] > 0
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לסעיף במבחן](exam-01.md#q7b) · [לרמזים ולתרגול](guide-01.md#q7b)

שימו לב להבדל בין ביטול מלא לביטול גדול מדי. הראשון מצליח ומשאיר רשומה עם 0 שעות. השני נכשל ומשאיר את ההזמנה כפי שהייתה.

<div dir="ltr">

```python
def update_hours(bookings, entry):
    action, band, hours = entry
    if action == "book":
        if band not in bookings:
            bookings[band] = 0
        bookings[band] += hours
        return True
    if band not in bookings or bookings[band] < hours:
        return False
    bookings[band] -= hours
    return True
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לסעיף במבחן](exam-01.md#q7c) · [לרמזים ולתרגול](guide-01.md#q7c)

מתחילים במילון ריק. אם <code dir="ltr">valid_booking</code> מחזירה <code dir="ltr">False</code>, מדלגים על הפעולה. אם <code dir="ltr">update_hours</code> מחזירה <code dir="ltr">False</code>, המילון נשאר כפי שהיה. בשני המקרים עוברים לפעולה הבאה.

<div dir="ltr">

```python
def process_bookings(entries):
    bookings = {}
    for entry in entries:
        if valid_booking(entry):
            update_hours(bookings, entry)
    return bookings
```

</div>

**מעקב אחר הדוגמה בסעיף ג**

<div dir="ltr">

| # | Action | Valid | Applied | State |
| --- | --- | --- | --- | --- |
| `1` | `["book", "Echo", 6]` | `True` | `True` | `{"Echo": 6}` |
| `2` | `["book", "Wave", 3]` | `True` | `True` | `{"Echo": 6, "Wave": 3}` |
| `3` | `["hold", "Echo", 2]` | `False` | `Skipped` | `{"Echo": 6, "Wave": 3}` |
| `4` | `["cancel", "Wave", 5]` | `True` | `False` | `{"Echo": 6, "Wave": 3}` |
| `5` | `["cancel", "Echo", 2]` | `True` | `True` | `{"Echo": 4, "Wave": 3}` |

</div>

הפעולה <code dir="ltr">hold</code> אינה מוכרת. אי אפשר לבטל 5 שעות ללהקת <code dir="ltr">Wave</code>, אבל הביטול הבא עבור <code dir="ltr">Echo</code> מתבצע.

<a name="q7d"></a>

### סעיף ד · להקות קבועות · 10 נקודות

[לסעיף במבחן](exam-01.md#q7d) · [לרמזים ולתרגול](guide-01.md#q7d)

משווים בעזרת <code dir="ltr">&gt;=</code>, כי להקה שהזמינה בדיוק את מספר השעות שבסף נכללת בתוצאה.

<div dir="ltr">

```python
def regular_bands(bookings, minimum):
    result = []
    for band in bookings:
        if bookings[band] >= minimum:
            result.append(band)
    return result
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לסעיף במבחן](exam-01.md#q7e) · [לרמזים ולתרגול](guide-01.md#q7e)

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
bookings = process_bookings(entries)
print(bookings)
print(regular_bands(bookings, 4))
```

</div>

**פלט אפשרי**

<div dir="ltr">

```text
{'Luna': 3, 'Wave': 4, 'Echo': 7}
['Wave', 'Echo']
```

</div>

גם סדר אחר של השמות ברשימה תקין.

---

<a name="checks"></a>

### בדיקות להרצה עצמית

[לתרגיל נוסף עם טבלת מעקב](guide-01.md#practice)

אפשר להדביק את הבדיקות אחרי הגדרות הפונקציות מסעיפים א עד ד. אם כל הבדיקות עוברות, לא יופיע פלט נוסף.

<div dir="ltr">

```python
assert valid_booking(["book", "Echo", 6]) is True
assert valid_booking(["cancel", "Echo", 2]) is True
assert valid_booking(["book", "Echo"]) is False
assert valid_booking(["cancel", "Echo", 2, 1]) is False
assert valid_booking(["other", "Echo", 4]) is False
assert valid_booking(["book", "Echo", 0]) is False

state = {"Echo": 6}
assert update_hours(state, ["book", "Echo", 2]) is True
assert state == {"Echo": 8}
assert update_hours(state, ["cancel", "Echo", 9]) is False
assert state == {"Echo": 8}
assert update_hours(state, ["cancel", "Echo", 8]) is True
assert state == {"Echo": 0}

entries = [
    ["book", "Echo", 6],
    ["book", "Wave", 3],
    ["hold", "Echo", 2],
    ["cancel", "Wave", 5],
    ["cancel", "Echo", 2]
]
assert process_bookings(entries) == {"Echo": 4, "Wave": 3}
assert process_bookings([]) == {}
assert sorted(regular_bands({"Echo": 6, "Wave": 2, "Luna": 4}, 4)) == ["Echo", "Luna"]
assert regular_bands({}, 4) == []
```

</div>

[למחוון הניקוד המפורט](solution-01.pdf) · עמוד 3

[כל המבחנים](README.md) · [למבחן](exam-01.md) · [למדריך התרגול](guide-01.md) · [פתרון ומחוון להדפסה](solution-01.pdf)

</div>
