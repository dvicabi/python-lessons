<div dir="rtl">

# פתרון מלא · מבוא לתכנות בפייתון · נוסח ג

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-03) · [כל המבחנים](README.md) · [למבחן](exam-03.md) · [למדריך התרגול](guide-03.md) · [פתרון ומחוון להדפסה](solution-03.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

## חלק א · קריאת קוד והסבר

במבחן עונים על שתיים מתוך שלוש שאלות. בכל שאלה מקבלים עד 7 נקודות על הפלט ועד 8 נקודות על ההסבר.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לשאלה במבחן](exam-03.md#q1) · [לרמזים ולתרגול](guide-03.md#q1)

**א. הפלט**

<div dir="ltr">

```text
BAL-O-N
```

</div>

**ב. מטרת הקוד**

התוכנית שומרת את האות הראשונה בכל רצף של אותיות זהות וכותבת אותה באות גדולה. כל חזרה רצופה נוספת מוחלפת במקף. אורך המחרוזת נשמר.

**טבלת מעקב**

<div dir="ltr">

| i | text[i] | result |
| --- | --- | --- |
| `0` | `b` | `B` |
| `1` | `a` | `BA` |
| `2` | `l` | `BAL` |
| `3` | `l` | `BAL-` |
| `4` | `o` | `BAL-O` |
| `5` | `o` | `BAL-O-` |
| `6` | `n` | `BAL-O-N` |

</div>

ההשוואה היא לתו הקודם במקור. ה־<code dir="ltr">l</code> השנייה וה־<code dir="ltr">o</code> השנייה הן החזרות היחידות.

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לשאלה במבחן](exam-03.md#q2) · [לרמזים ולתרגול](guide-03.md#q2)

**א. הפלט**

<div dir="ltr">

```text
4
TSTXSX
```

</div>

**ב. מטרת הקוד**

מילה בת שלוש אותיות באינדקס זוגי מוסיפה 3 נקודות ומסומנת ב־<code dir="ltr">T</code>. מילה קצרה משלוש אותיות מפחיתה נקודה ומסומנת ב־<code dir="ltr">S</code>. כל השאר מקבלות <code dir="ltr">X</code> בלי לשנות את הציון.

**טבלת מעקב**

<div dir="ltr">

| i | word | score | marks |
| --- | --- | --- | --- |
| `0` | `sun` | `3` | `T` |
| `1` | `to` | `2` | `TS` |
| `2` | `map` | `5` | `TST` |
| `3` | `bird` | `5` | `TSTX` |
| `4` | `a` | `4` | `TSTXS` |
| `5` | `road` | `4` | `TSTXSX` |

</div>

המילים <code dir="ltr">sun</code> ו־<code dir="ltr">map</code> מזכות בנקודות. המילים <code dir="ltr">to</code> ו־<code dir="ltr">a</code> מפחיתות נקודה כל אחת. הציונים הם <code dir="ltr">3, 2, 5, 5, 4, 4</code>.

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לשאלה במבחן](exam-03.md#q3) · [לרמזים ולתרגול](guide-03.md#q3)

**א. הפלט**

<div dir="ltr">

```text
[9, 6, 0]
3
```

</div>

**ב. מטרת הקוד**

הפונקציה מחזירה את המספרים שמתחלקים במחלק הנתון ללא שארית. היא שומרת את ההופעה הראשונה של כל מספר ובאותו סדר. מודפסים הרשימה ואורכה.

**טבלת מעקב**

<div dir="ltr">

| n | result |
| --- | --- |
| `9` | `[9]` |
| `4` | `[9]` |
| `6` | `[9, 6]` |
| `9` | `[9, 6]` |
| `0` | `[9, 6, 0]` |
| `5` | `[9, 6, 0]` |
| `6` | `[9, 6, 0]` |

</div>

השארית של 0 בחלוקה ל־3 היא 0. המספרים 9 ו־6 מופיעים פעמיים בקלט, אך כל אחד נשמר פעם אחת.

---

## חלק ב · שאלות רב־ברירה

**שאלה 4 · א** | **שאלה 5 · ג** | **שאלה 6 · ב**

<a name="q4"></a>

### שאלה 4 · תשובה א

[לשאלה במבחן](exam-03.md#q4) · [לרמזים ולתרגול](guide-03.md#q4)

<div dir="ltr">

```python
code = input("Code: ")
```

</div>

הפונקציה <code dir="ltr">input</code> מחזירה מחרוזת ושומרת את שני האפסים. לאחר המרה למספר, המרה חזרה למחרוזת כבר לא תשחזר אותם.

<a name="q5"></a>

### שאלה 5 · תשובה ג

[לשאלה במבחן](exam-03.md#q5) · [לרמזים ולתרגול](guide-03.md#q5)

<div dir="ltr">

```text
['tea', 'coffee', 'juice']
tea
6
```

</div>

הפסיק קובע את החלוקה. באינדקס 0 נמצאת המילה <code dir="ltr">tea</code>. הפונקציה <code dir="ltr">len</code> מופעלת על <code dir="ltr">coffee</code> שבאינדקס 1, ובה שש אותיות.

<a name="q6"></a>

### שאלה 6 · תשובה ב

[לשאלה במבחן](exam-03.md#q6) · [לרמזים ולתרגול](guide-03.md#q6)

<div dir="ltr">

```text
1
3
7
```

</div>

אחרי כל הדפסה מכפילים ב־2 ומוסיפים 1. הערך הבא אחרי 7 הוא 15, והוא כבר אינו קטן מ־15.

---

<a name="q7"></a>

## חלק ג · שאלה 7 · רישום לסדנאות

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לשאלה במבחן](exam-03.md#q7) · [לרמזים ולתרגול](guide-03.md#q7)

<a name="q7a"></a>

### סעיף א · בדיקת תקינות · 10 נקודות

[לסעיף במבחן](exam-03.md#q7a) · [לרמזים ולתרגול](guide-03.md#q7a)

בודקים קודם את האורך כדי שפעולה חסרה לא תגרום לשגיאת אינדקס. במבנה <code dir="ltr">[action, workshop, seats]</code> סוג הפעולה נמצא באינדקס <code dir="ltr">0</code>. הערך באינדקס <code dir="ltr">2</code> חייב להיות חיובי.

<div dir="ltr">

```python
def valid_request(request):
    if len(request) != 3:
        return False
    action = request[0]
    return action in ["open", "join"] and request[2] > 0
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לסעיף במבחן](exam-03.md#q7b) · [לרמזים ולתרגול](guide-03.md#q7b)

המפתח נשאר במילון גם כשהסדנה מלאה. לכן לא ניתן לפתוח אותה מחדש, והסינון כן מחזיר את שמה עבור סף חיובי.

<div dir="ltr">

```python
def update_seats(free, request):
    action, workshop, seats = request
    if action == "open":
        if workshop in free:
            return False
        free[workshop] = seats
        return True
    if workshop not in free or free[workshop] < seats:
        return False
    free[workshop] -= seats
    return True
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לסעיף במבחן](exam-03.md#q7c) · [לרמזים ולתרגול](guide-03.md#q7c)

מתחילים במילון ריק. אם <code dir="ltr">valid_request</code> מחזירה <code dir="ltr">False</code>, מדלגים על הפעולה. אם <code dir="ltr">update_seats</code> מחזירה <code dir="ltr">False</code>, המילון נשאר כפי שהיה. בשני המקרים עוברים לפעולה הבאה.

<div dir="ltr">

```python
def process_requests(requests):
    free = {}
    for request in requests:
        if valid_request(request):
            update_seats(free, request)
    return free
```

</div>

**מעקב אחר הדוגמה בסעיף ג**

<div dir="ltr">

| # | Action | Valid | Applied | State |
| --- | --- | --- | --- | --- |
| `1` | `["open", "Art", 8]` | `True` | `True` | `{"Art": 8}` |
| `2` | `["open", "Music", 5]` | `True` | `True` | `{"Art": 8, "Music": 5}` |
| `3` | `["leave", "Art", 1]` | `False` | `Skipped` | `{"Art": 8, "Music": 5}` |
| `4` | `["join", "Music", 7]` | `True` | `False` | `{"Art": 8, "Music": 5}` |
| `5` | `["join", "Art", 3]` | `True` | `True` | `{"Art": 5, "Music": 5}` |

</div>

הפעולה <code dir="ltr">leave</code> אינה מוכרת. בסדנת המוזיקה אין מקום לכל הקבוצה. הרישום לסדנת הציור מתבצע כרגיל.

<a name="q7d"></a>

### סעיף ד · סדנאות שעומדות להתמלא · 10 נקודות

[לסעיף במבחן](exam-03.md#q7d) · [לרמזים ולתרגול](guide-03.md#q7d)

משווים בעזרת <code dir="ltr">&lt;</code>. כאשר הסף הוא 3, סדנה עם 2 מקומות פנויים נכללת בתוצאה וסדנה עם 3 מקומות פנויים נשארת בחוץ.

<div dir="ltr">

```python
def almost_full(free, threshold):
    result = []
    for workshop in free:
        if free[workshop] < threshold:
            result.append(workshop)
    return result
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לסעיף במבחן](exam-03.md#q7e) · [לרמזים ולתרגול](guide-03.md#q7e)

<div dir="ltr">

```python
requests = [
    ["open", "Yoga", 8],
    ["open", "Art", 6],
    ["join", "Yoga", 5],
    ["open", "Music", 4],
    ["join", "Art", 6],
    ["join", "Music", 2]
]
free = process_requests(requests)
print(free)
print(almost_full(free, 3))
```

</div>

**פלט אפשרי**

<div dir="ltr">

```text
{'Yoga': 3, 'Art': 0, 'Music': 2}
['Art', 'Music']
```

</div>

גם סדר אחר של השמות ברשימה תקין.

---

<a name="checks"></a>

### בדיקות להרצה עצמית

[לתרגיל נוסף עם טבלת מעקב](guide-03.md#practice)

אפשר להדביק את הבדיקות אחרי הגדרות הפונקציות מסעיפים א עד ד. אם כל הבדיקות עוברות, לא יופיע פלט נוסף.

<div dir="ltr">

```python
assert valid_request(["open", "Art", 8]) is True
assert valid_request(["join", "Art", 2]) is True
assert valid_request(["open", "Art"]) is False
assert valid_request(["join", "Art", 2, 1]) is False
assert valid_request(["other", "Art", 4]) is False
assert valid_request(["open", "Art", 0]) is False

state = {"Art": 8}
assert update_seats(state, ["open", "Art", 6]) is False
assert state == {"Art": 8}
assert update_seats(state, ["join", "Art", 3]) is True
assert state == {"Art": 5}
assert update_seats(state, ["join", "Art", 6]) is False
assert state == {"Art": 5}

requests = [
    ["open", "Art", 8],
    ["open", "Music", 5],
    ["leave", "Art", 1],
    ["join", "Music", 7],
    ["join", "Art", 3]
]
assert process_requests(requests) == {"Art": 5, "Music": 5}
assert process_requests([]) == {}
assert sorted(almost_full({"Art": 0, "Music": 3, "Yoga": 2}, 3)) == ["Art", "Yoga"]
assert almost_full({}, 3) == []
```

</div>

[למחוון הניקוד המפורט](solution-03.pdf) · עמוד 3

[כל המבחנים](README.md) · [למבחן](exam-03.md) · [למדריך התרגול](guide-03.md) · [פתרון ומחוון להדפסה](solution-03.pdf)

</div>
