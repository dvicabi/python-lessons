<div dir="rtl">

# פתרון מלא · מבוא לתכנות בפייתון · נוסח ד

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-04) · [כל המבחנים](README.md) · [למבחן](exam-04.md) · [למדריך התרגול](guide-04.md) · [פתרון ומחוון להדפסה](solution-04.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

## חלק א · קריאת קוד והסבר

במבחן עונים על שתיים מתוך שלוש שאלות. בכל שאלה מקבלים עד 7 נקודות על הפלט ועד 8 נקודות על ההסבר.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לשאלה במבחן](exam-04.md#q1) · [לרמזים ולתרגול](guide-04.md#q1)

**א. הפלט**

<div dir="ltr">

```text
GO-UP-NOW
```

</div>

**ב. מטרת הקוד**

התוכנית משנה את האותיות לאותיות גדולות ומחליפה כל רווח וכל קו תחתון במקף. היא שומרת על סדר התווים ועל אורך הטקסט.

**טבלת מעקב**

<div dir="ltr">

| i | text[i] | result |
| --- | --- | --- |
| `0` | `g` | `G` |
| `1` | `o` | `GO` |
| `2` | `_` | `GO-` |
| `3` | `u` | `GO-U` |
| `4` | `p` | `GO-UP` |
| `5` | `" "` | `GO-UP-` |
| `6` | `n` | `GO-UP-N` |
| `7` | `o` | `GO-UP-NO` |
| `8` | `w` | `GO-UP-NOW` |

</div>

גם הקו התחתון אחרי <code dir="ltr">go</code> וגם הרווח אחרי <code dir="ltr">up</code> מפיקים מקף אחד כל אחד.

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לשאלה במבחן](exam-04.md#q2) · [לרמזים ולתרגול](guide-04.md#q2)

**א. הפלט**

<div dir="ltr">

```text
4
PNPZNZ
```

</div>

**ב. מטרת הקוד**

התוכנית סוכמת את כל המספרים השליליים ואת החיוביים שבאינדקס זוגי בלבד. היא מסמנת חיובי שנכלל ב־<code dir="ltr">P</code>, שלילי ב־<code dir="ltr">N</code> וכל ערך שלא נכלל ב־<code dir="ltr">Z</code>.

**טבלת מעקב**

<div dir="ltr">

| i | change | total | log |
| --- | --- | --- | --- |
| `0` | `5` | `5` | `P` |
| `1` | `-2` | `3` | `PN` |
| `2` | `4` | `7` | `PNP` |
| `3` | `0` | `7` | `PNPZ` |
| `4` | `-3` | `4` | `PNPZN` |
| `5` | `6` | `4` | `PNPZNZ` |

</div>

הוספת ערך שלילי מקטינה את הסכום. גם 6 מסומן ב־<code dir="ltr">Z</code> כי האינדקס שלו אי־זוגי. הסכומים הם <code dir="ltr">5, 3, 7, 7, 4, 4</code>.

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לשאלה במבחן](exam-04.md#q3) · [לרמזים ולתרגול](guide-04.md#q3)

**א. הפלט**

<div dir="ltr">

```text
['c', 'd', 'a']
3
```

</div>

**ב. מטרת הקוד**

הפונקציה בוחרת מילים באורך הנתון ושומרת רק את האות הראשונה של כל אחת מהן. כל אות מתווספת פעם אחת לפי סדר הופעתה. מודפסים הרשימה ואורכה.

**טבלת מעקב**

<div dir="ltr">

| word | letters |
| --- | --- |
| `cat` | `['c']` |
| `car` | `['c']` |
| `bear` | `['c']` |
| `dog` | `['c', 'd']` |
| `cow` | `['c', 'd']` |
| `ant` | `['c', 'd', 'a']` |

</div>

המילים <code dir="ltr">cat</code>, <code dir="ltr">car</code> ו־<code dir="ltr">cow</code> תורמות יחד אות אחת בלבד. המילה <code dir="ltr">bear</code> ארוכה מדי.

---

## חלק ב · שאלות רב־ברירה

**שאלה 4 · ב** | **שאלה 5 · ד** | **שאלה 6 · ג**

<a name="q4"></a>

### שאלה 4 · תשובה ב

[לשאלה במבחן](exam-04.md#q4) · [לרמזים ולתרגול](guide-04.md#q4)

<div dir="ltr">

```python
points = int(input("Hits: ")) * 2
```

</div>

המרה לפני הכפל מאפשרת כפל מספרי. הכפלת מחרוזת משכפלת אותה ל־<code dir="ltr">&quot;66&quot;</code>. המרה למחרוזת אחרי הכפל אינה נותנת מספר שלם.

<a name="q5"></a>

### שאלה 5 · תשובה ד

[לשאלה במבחן](exam-04.md#q5) · [לרמזים ולתרגול](guide-04.md#q5)

<div dir="ltr">

```text
['north', 'west', 'east']
west
5
```

</div>

האינדקס <code dir="ltr">-2</code> מצביע על המילה השנייה מהסוף, <code dir="ltr">west</code>. האינדקס 0 מצביע על <code dir="ltr">north</code> שבה חמש אותיות.

<a name="q6"></a>

### שאלה 6 · תשובה ג

[לשאלה במבחן](exam-04.md#q6) · [לרמזים ולתרגול](guide-04.md#q6)

<div dir="ltr">

```text
4
8
16
32
```

</div>

הכפלה קודמת להדפסה. הסבב שמתחיל ב־16 כבר עבר את בדיקת התנאי, ולכן 32 מודפס לפני שהלולאה נעצרת.

---

<a name="q7"></a>

## חלק ג · שאלה 7 · ניקוד בתחרות קליעה

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לשאלה במבחן](exam-04.md#q7) · [לרמזים ולתרגול](guide-04.md#q7)

<a name="q7a"></a>

### סעיף א · בדיקת תקינות · 10 נקודות

[לסעיף במבחן](exam-04.md#q7a) · [לרמזים ולתרגול](guide-04.md#q7a)

בודקים קודם את האורך כדי שפעולה חסרה לא תגרום לשגיאת אינדקס. במבנה <code dir="ltr">[player, action, points]</code> סוג הפעולה נמצא באינדקס <code dir="ltr">1</code>. הערך באינדקס <code dir="ltr">2</code> חייב להיות חיובי.

<div dir="ltr">

```python
def valid_shot(shot):
    if len(shot) != 3:
        return False
    action = shot[1]
    return action in ["hit", "miss"] and shot[2] > 0
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לסעיף במבחן](exam-04.md#q7b) · [לרמזים ולתרגול](guide-04.md#q7b)

בהחטאה של שחקן עם ניקוד חיובי הפעולה מצליחה גם אם הקנס גדול מהניקוד. אם לשחקן כבר יש 0 נקודות, אותה פעולה נכשלת.

<div dir="ltr">

```python
def update_score(scores, shot):
    player, action, points = shot
    if action == "hit":
        if player not in scores:
            scores[player] = 0
        scores[player] += points
        return True
    if player not in scores or scores[player] == 0:
        return False
    scores[player] = max(0, scores[player] - points)
    return True
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לסעיף במבחן](exam-04.md#q7c) · [לרמזים ולתרגול](guide-04.md#q7c)

מתחילים במילון ריק. אם <code dir="ltr">valid_shot</code> מחזירה <code dir="ltr">False</code>, מדלגים על הפעולה. אם <code dir="ltr">update_score</code> מחזירה <code dir="ltr">False</code>, המילון נשאר כפי שהיה. בשני המקרים עוברים לפעולה הבאה.

<div dir="ltr">

```python
def process_shots(shots):
    scores = {}
    for shot in shots:
        if valid_shot(shot):
            update_score(scores, shot)
    return scores
```

</div>

**מעקב אחר הדוגמה בסעיף ג**

<div dir="ltr">

| # | Action | Valid | Applied | State |
| --- | --- | --- | --- | --- |
| `1` | `["Tal", "hit", 7]` | `True` | `True` | `{"Tal": 7}` |
| `2` | `["Adi", "hit", 4]` | `True` | `True` | `{"Tal": 7, "Adi": 4}` |
| `3` | `["Tal", "skip", 3]` | `False` | `Skipped` | `{"Tal": 7, "Adi": 4}` |
| `4` | `["Ron", "miss", 1]` | `True` | `False` | `{"Tal": 7, "Adi": 4}` |
| `5` | `["Adi", "miss", 6]` | `True` | `True` | `{"Tal": 7, "Adi": 0}` |

</div>

הפעולה <code dir="ltr">skip</code> אינה מוכרת. רון עדיין לא צבר נקודות, ולכן לא נוצרת עבורו רשומה. הניקוד של עדי יורד ל־0.

<a name="q7d"></a>

### סעיף ד · שחקנים שעברו את היעד · 10 נקודות

[לסעיף במבחן](exam-04.md#q7d) · [לרמזים ולתרגול](guide-04.md#q7d)

משווים בעזרת <code dir="ltr">&gt;</code>. כאשר היעד הוא 5, ניקוד של 5 אינו מספיק וניקוד של 6 כן מספיק.

<div dir="ltr">

```python
def leaders(scores, target):
    result = []
    for player in scores:
        if scores[player] > target:
            result.append(player)
    return result
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לסעיף במבחן](exam-04.md#q7e) · [לרמזים ולתרגול](guide-04.md#q7e)

<div dir="ltr">

```python
shots = [
    ["Ron", "hit", 8],
    ["Adi", "hit", 5],
    ["Ron", "miss", 2],
    ["Tal", "hit", 4],
    ["Tal", "miss", 6],
    ["Adi", "hit", 2]
]
scores = process_shots(shots)
print(scores)
print(leaders(scores, 5))
```

</div>

**פלט אפשרי**

<div dir="ltr">

```text
{'Ron': 6, 'Adi': 7, 'Tal': 0}
['Ron', 'Adi']
```

</div>

גם סדר אחר של השמות ברשימה תקין.

---

<a name="checks"></a>

### בדיקות להרצה עצמית

[לתרגיל נוסף עם טבלת מעקב](guide-04.md#practice)

אפשר להדביק את הבדיקות אחרי הגדרות הפונקציות מסעיפים א עד ד. אם כל הבדיקות עוברות, לא יופיע פלט נוסף.

<div dir="ltr">

```python
assert valid_shot(["Tal", "hit", 7]) is True
assert valid_shot(["Tal", "miss", 2]) is True
assert valid_shot(["Tal", "hit"]) is False
assert valid_shot(["Tal", "miss", 2, 1]) is False
assert valid_shot(["Tal", "other", 4]) is False
assert valid_shot(["Tal", "hit", 0]) is False

state = {"Tal": 7}
assert update_score(state, ["Tal", "miss", 9]) is True
assert state == {"Tal": 0}
assert update_score(state, ["Tal", "miss", 1]) is False
assert state == {"Tal": 0}
assert update_score(state, ["Tal", "hit", 3]) is True
assert state == {"Tal": 3}

shots = [
    ["Tal", "hit", 7],
    ["Adi", "hit", 4],
    ["Tal", "skip", 3],
    ["Ron", "miss", 1],
    ["Adi", "miss", 6]
]
assert process_shots(shots) == {"Tal": 7, "Adi": 0}
assert process_shots([]) == {}
assert sorted(leaders({"Tal": 9, "Adi": 5, "Ron": 6}, 5)) == ["Ron", "Tal"]
assert leaders({}, 5) == []
```

</div>

[למחוון הניקוד המפורט](solution-04.pdf) · עמוד 3

[כל המבחנים](README.md) · [למבחן](exam-04.md) · [למדריך התרגול](guide-04.md) · [פתרון ומחוון להדפסה](solution-04.pdf)

</div>
