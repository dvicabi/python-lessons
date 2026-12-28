<div dir="rtl">

# פתרון מלא · מבוא לתכנות בפייתון · נוסח ב

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-02) · [כל המבחנים](README.md) · [למבחן](exam-02.md) · [למדריך התרגול](guide-02.md) · [פתרון ומחוון להדפסה](solution-02.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

## חלק א · קריאת קוד והסבר

במבחן עונים על שתיים מתוך שלוש שאלות. בכל שאלה מקבלים עד 7 נקודות על הפלט ועד 8 נקודות על ההסבר.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לשאלה במבחן](exam-02.md#q1) · [לרמזים ולתרגול](guide-02.md#q1)

**א. הפלט**

<div dir="ltr">

```text
*N***C
```

</div>

**ב. מטרת הקוד**

התוכנית קוראת את המילה מהסוף להתחלה. כל הופעה של <code dir="ltr">a</code> או <code dir="ltr">b</code> הופכת לכוכבית, ושאר האותיות נכתבות באות גדולה.

**טבלת מעקב**

<div dir="ltr">

| i | word[i] | result |
| --- | --- | --- |
| `5` | `a` | `*` |
| `4` | `n` | `*N` |
| `3` | `a` | `*N*` |
| `2` | `b` | `*N**` |
| `1` | `a` | `*N***` |
| `0` | `c` | `*N***C` |

</div>

התו הראשון שנבדק הוא האות האחרונה במילה. התנאי כולל גם את אינדקס 0, ולכן התוצאה מסתיימת ב־<code dir="ltr">C</code>.

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לשאלה במבחן](exam-02.md#q2) · [לרמזים ולתרגול](guide-02.md#q2)

**א. הפלט**

<div dir="ltr">

```text
1
ABCCBC
```

</div>

**ב. מטרת הקוד**

התוכנית משווה כל ערך לאינדקס שלו. ערך זוגי שגדול מהאינדקס מוסיף את ערכו ומקבל <code dir="ltr">A</code>. שוויון מוסיף נקודה ומקבל <code dir="ltr">B</code>. כל מקרה אחר מפחית נקודה ומקבל <code dir="ltr">C</code>.

**טבלת מעקב**

<div dir="ltr">

| i | value | total | signs |
| --- | --- | --- | --- |
| `0` | `2` | `2` | `A` |
| `1` | `1` | `3` | `AB` |
| `2` | `5` | `2` | `ABC` |
| `3` | `0` | `1` | `ABCC` |
| `4` | `4` | `2` | `ABCCB` |
| `5` | `3` | `1` | `ABCCBC` |

</div>

הערך 5 גדול מהאינדקס שלו אבל אי־זוגי. ב־4 מתקיים שוויון. הסכומים הם <code dir="ltr">2, 3, 2, 1, 2, 1</code>.

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לשאלה במבחן](exam-02.md#q3) · [לרמזים ולתרגול](guide-02.md#q3)

**א. הפלט**

<div dir="ltr">

```text
['sun', 'sea', 'sky']
3
```

</div>

**ב. מטרת הקוד**

הפונקציה בוחרת מילים שמתחילות באות הנתונה, תוך הבחנה בין אות גדולה לקטנה. כל מילה נשמרת פעם אחת לפי סדר הופעתה. מודפסים הרשימה ואורכה.

**טבלת מעקב**

<div dir="ltr">

| word | chosen |
| --- | --- |
| `sun` | `['sun']` |
| `sea` | `['sun', 'sea']` |
| `sky` | `['sun', 'sea', 'sky']` |
| `sun` | `['sun', 'sea', 'sky']` |
| `rain` | `['sun', 'sea', 'sky']` |
| `Sea` | `['sun', 'sea', 'sky']` |

</div>

המילה <code dir="ltr">sun</code> חוזרת ולכן אינה מתווספת שוב. המילה <code dir="ltr">Sea</code> מתחילה ב־<code dir="ltr">S</code> גדולה. הקלט בדוגמה כולל מילים שאינן ריקות.

---

## חלק ב · שאלות רב־ברירה

**שאלה 4 · ד** | **שאלה 5 · ב** | **שאלה 6 · א**

<a name="q4"></a>

### שאלה 4 · תשובה ד

[לשאלה במבחן](exam-02.md#q4) · [לרמזים ולתרגול](guide-02.md#q4)

<div dir="ltr">

```python
price = float(input("Price: "))
```

</div>

הקלט הוא מחרוזת. המרה באמצעות <code dir="ltr">float</code> שומרת את החלק השברי. המרה ישירה של <code dir="ltr">&quot;7.5&quot;</code> עם <code dir="ltr">int</code> תגרום לשגיאה.

<a name="q5"></a>

### שאלה 5 · תשובה ב

[לשאלה במבחן](exam-02.md#q5) · [לרמזים ולתרגול](guide-02.md#q5)

<div dir="ltr">

```text
['metro', 'bus', 'taxi']
taxi
5
```

</div>

הנקודתיים מפרידות בין שלוש מילים. האינדקס <code dir="ltr">-1</code> מחזיר את האחרונה, <code dir="ltr">taxi</code>. האורך שנמדד הוא של הראשונה, <code dir="ltr">metro</code>.

<a name="q6"></a>

### שאלה 6 · תשובה א

[לשאלה במבחן](exam-02.md#q6) · [לרמזים ולתרגול](guide-02.md#q6)

<div dir="ltr">

```text
13
9
5
```

</div>

החיסור מתבצע לפני ההדפסה. הסבב שמתחיל ב־9 מדפיס 5. הבדיקה הבאה נכשלת, ולכן אין סבב נוסף.

---

<a name="q7"></a>

## חלק ג · שאלה 7 · תוצאות במרוץ נגד השעון

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לשאלה במבחן](exam-02.md#q7) · [לרמזים ולתרגול](guide-02.md#q7)

<a name="q7a"></a>

### סעיף א · בדיקת תקינות · 10 נקודות

[לסעיף במבחן](exam-02.md#q7a) · [לרמזים ולתרגול](guide-02.md#q7a)

בודקים קודם את האורך כדי שפעולה חסרה לא תגרום לשגיאת אינדקס. במבנה <code dir="ltr">[runner, action, seconds]</code> סוג הפעולה נמצא באינדקס <code dir="ltr">1</code>. הערך באינדקס <code dir="ltr">2</code> חייב להיות חיובי.

<div dir="ltr">

```python
def valid_result(event):
    if len(event) != 3:
        return False
    action = event[1]
    return action in ["run", "penalty"] and event[2] > 0
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לסעיף במבחן](exam-02.md#q7b) · [לרמזים ולתרגול](guide-02.md#q7b)

בדקו במיוחד את רצף הדוגמה בסעיף ב. ריצה של 62 שניות מתקבלת אחרי העונש כי הזמן הרשמי באותו רגע הוא 64, גם אם בעבר נמדדו 60 שניות.

<div dir="ltr">

```python
def update_time(times, event):
    runner, action, seconds = event
    if action == "run":
        if runner in times and times[runner] <= seconds:
            return False
        times[runner] = seconds
        return True
    if runner not in times:
        return False
    times[runner] += seconds
    return True
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לסעיף במבחן](exam-02.md#q7c) · [לרמזים ולתרגול](guide-02.md#q7c)

מתחילים במילון ריק. אם <code dir="ltr">valid_result</code> מחזירה <code dir="ltr">False</code>, מדלגים על הפעולה. אם <code dir="ltr">update_time</code> מחזירה <code dir="ltr">False</code>, המילון נשאר כפי שהיה. בשני המקרים עוברים לפעולה הבאה.

<div dir="ltr">

```python
def process_results(events):
    times = {}
    for event in events:
        if valid_result(event):
            update_time(times, event)
    return times
```

</div>

**מעקב אחר הדוגמה בסעיף ג**

<div dir="ltr">

| # | Action | Valid | Applied | State |
| --- | --- | --- | --- | --- |
| `1` | `["Noa", "run", 60]` | `True` | `True` | `{"Noa": 60}` |
| `2` | `["Dan", "run", 54]` | `True` | `True` | `{"Noa": 60, "Dan": 54}` |
| `3` | `["Dan", "skip", 1]` | `False` | `Skipped` | `{"Noa": 60, "Dan": 54}` |
| `4` | `["Noa", "run", 63]` | `True` | `False` | `{"Noa": 60, "Dan": 54}` |
| `5` | `["Dan", "penalty", 2]` | `True` | `True` | `{"Noa": 60, "Dan": 56}` |

</div>

הפעולה <code dir="ltr">skip</code> אינה מוכרת. הריצה השנייה של נועה איטית יותר, ולכן זמנה נשמר. דן מקבל שתי שניות עונש.

<a name="q7d"></a>

### סעיף ד · העפלה לשלב הבא · 10 נקודות

[לסעיף במבחן](exam-02.md#q7d) · [לרמזים ולתרגול](guide-02.md#q7d)

זמן קצר יותר עדיף. משווים בעזרת <code dir="ltr">&lt;=</code> כדי לכלול גם מי שהגיע בדיוק בזמן הסף.

<div dir="ltr">

```python
def qualifiers(times, limit):
    result = []
    for runner in times:
        if times[runner] <= limit:
            result.append(runner)
    return result
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לסעיף במבחן](exam-02.md#q7e) · [לרמזים ולתרגול](guide-02.md#q7e)

<div dir="ltr">

```python
events = [
    ["Gal", "run", 64],
    ["Noa", "run", 58],
    ["Gal", "run", 60],
    ["Dan", "run", 55],
    ["Dan", "run", 57],
    ["Noa", "penalty", 3]
]
times = process_results(events)
print(times)
print(qualifiers(times, 60))
```

</div>

**פלט אפשרי**

<div dir="ltr">

```text
{'Gal': 60, 'Noa': 61, 'Dan': 55}
['Gal', 'Dan']
```

</div>

גם סדר אחר של השמות ברשימה תקין.

---

<a name="checks"></a>

### בדיקות להרצה עצמית

[לתרגיל נוסף עם טבלת מעקב](guide-02.md#practice)

אפשר להדביק את הבדיקות אחרי הגדרות הפונקציות מסעיפים א עד ד. אם כל הבדיקות עוברות, לא יופיע פלט נוסף.

<div dir="ltr">

```python
assert valid_result(["Noa", "run", 60]) is True
assert valid_result(["Noa", "penalty", 2]) is True
assert valid_result(["Noa", "run"]) is False
assert valid_result(["Noa", "penalty", 2, 1]) is False
assert valid_result(["Noa", "other", 4]) is False
assert valid_result(["Noa", "run", 0]) is False

state = {"Noa": 60}
assert update_time(state, ["Noa", "run", 60]) is False
assert state == {"Noa": 60}
assert update_time(state, ["Noa", "penalty", 4]) is True
assert state == {"Noa": 64}
assert update_time(state, ["Noa", "run", 62]) is True
assert state == {"Noa": 62}

events = [
    ["Noa", "run", 60],
    ["Dan", "run", 54],
    ["Dan", "skip", 1],
    ["Noa", "run", 63],
    ["Dan", "penalty", 2]
]
assert process_results(events) == {"Noa": 60, "Dan": 56}
assert process_results([]) == {}
assert sorted(qualifiers({"Noa": 59, "Dan": 63, "Gal": 60}, 60)) == ["Gal", "Noa"]
assert qualifiers({}, 60) == []
```

</div>

[למחוון הניקוד המפורט](solution-02.pdf) · עמוד 3

[כל המבחנים](README.md) · [למבחן](exam-02.md) · [למדריך התרגול](guide-02.md) · [פתרון ומחוון להדפסה](solution-02.pdf)

</div>
