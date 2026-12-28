<div dir="rtl">

# מבוא לתכנות בפייתון · נוסח ד

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-04) · [כל המבחנים](README.md) · [למדריך התרגול](guide-04.md) · [לפתרון המלא](solution-04.md) · [מבחן להדפסה](exam-04.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

**100 נקודות** · הקפידו על סדר השורות בפלט, על הזחות בקוד ועל שימוש בשמות הפונקציות הנתונים.

## חלק א · קריאת קוד והסבר · 30 נקודות

בחרו שתיים מתוך שאלות 1 עד 3. כל שאלה שווה 15 נקודות.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לרמזים ולתרגול](guide-04.md#q1) · [לפתרון השאלה](solution-04.md#q1)

<div dir="ltr">

```python
text = "go_up now"
i = 0
result = ""

while i < len(text):
    if text[i] == "_" or text[i] == " ":
        result += "-"
    else:
        result += text[i].upper()
    i += 1

print(result)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לרמזים ולתרגול](guide-04.md#q2) · [לפתרון השאלה](solution-04.md#q2)

<div dir="ltr">

```python
changes = [5, -2, 4, 0, -3, 6]
total = 0
log = ""

for i, change in enumerate(changes):
    if i % 2 == 0 and change > 0:
        total += change
        log += "P"
    elif change < 0:
        total += change
        log += "N"
    else:
        log += "Z"

print(total)
print(log)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לרמזים ולתרגול](guide-04.md#q3) · [לפתרון השאלה](solution-04.md#q3)

<div dir="ltr">

```python
def select_letters(words, size):
    letters = []
    for word in words:
        if len(word) == size and word[0] not in letters:
            letters.append(word[0])
    return letters

data = ["cat", "car", "bear", "dog", "cow", "ant"]
result = select_letters(data, 3)
print(result)
print(len(result))
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת הפונקציה ואת הקשר בין ערך ההחזרה לפלט. (8 נקודות)

## חלק ב · שאלות רב־ברירה · 20 נקודות

בחרו שתיים מתוך שאלות 4 עד 6. בכל שאלה שבחרתם סמנו תשובה אחת בלבד. כל שאלה שווה 10 נקודות.

<a name="q4"></a>

### שאלה 4

[לרמזים ולתרגול](guide-04.md#q4) · [לפתרון השאלה](solution-04.md#q4)

המשתמש מקליד <code dir="ltr">6</code>. איזו שורה תשמור ב־<code dir="ltr">points</code> את המספר השלם 12?

**א.**

<div dir="ltr">

```python
points = input("Hits: ") * 2
```

</div>

**ב.**

<div dir="ltr">

```python
points = int(input("Hits: ")) * 2
```

</div>

**ג.**

<div dir="ltr">

```python
points = int(input("Hits: ") * 2)
```

</div>

**ד.**

<div dir="ltr">

```python
points = str(int(input("Hits: ")) * 2)
```

</div>

<a name="q5"></a>

### שאלה 5

[לרמזים ולתרגול](guide-04.md#q5) · [לפתרון השאלה](solution-04.md#q5)

מה יודפס בשלוש שורות הפלט?

<div dir="ltr">

```python
text = "north west east"
parts = text.split()
print(parts)
print(parts[-2])
print(len(parts[0]))
```

</div>

**א.**

<div dir="ltr">

```text
['north', 'west', 'east']
east
5
```

</div>

**ב.**

<div dir="ltr">

```text
['north', 'west', 'east']
west
3
```

</div>

**ג.**

<div dir="ltr">

```text
['north', 'west', 'east']
west
4
```

</div>

**ד.**

<div dir="ltr">

```text
['north', 'west', 'east']
west
5
```

</div>

<a name="q6"></a>

### שאלה 6

[לרמזים ולתרגול](guide-04.md#q6) · [לפתרון השאלה](solution-04.md#q6)

מה תדפיס הלולאה?

<div dir="ltr">

```python
n = 2
while n < 20:
    n *= 2
    print(n)
```

</div>

**א.**

<div dir="ltr">

```text
2
4
8
16
```

</div>

**ב.**

<div dir="ltr">

```text
4
8
16
```

</div>

**ג.**

<div dir="ltr">

```text
4
8
16
32
```

</div>

**ד.**

<div dir="ltr">

```text
2
4
8
16
32
```

</div>

## חלק ג · כתיבת קוד · 50 נקודות

<a name="q7"></a>

### שאלה 7 · ניקוד בתחרות קליעה

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לרמזים ולתרגול](guide-04.md#q7) · [לפתרון השאלה](solution-04.md#q7)

ענו על כל חמשת הסעיפים בפייתון 3. השתמשו בחתימות הנתונות, בשמות ברורים ובהזחות נכונות. אין להשתמש במחלקות. אין צורך בקלט מהמשתמש.

בתחרות קליעה כל פגיעה מזכה בנקודות וכל החטאה עלולה להפחית נקודות. המילון מקשר בין שם השחקן לניקוד הנוכחי שלו. הניקוד לעולם אינו שלילי.

**מבנה הפעולה**

<div dir="ltr">

```text
[player, action, points]
```

</div>

שם השחקן הוא מחרוזת ומספר הנקודות הוא מספר שלם. לדוגמה, טל קיבל 7 נקודות על פגיעה ואז איבד 2 נקודות בעקבות החטאה.

<div dir="ltr">

```python
["Tal", "hit", 7]
["Tal", "miss", 2]
```

</div>

<a name="q7a"></a>

### סעיף א · בדיקת תקינות של פעולה · 10 נקודות

[לרמזים ולתרגול](guide-04.md#q7a) · [לפתרון הסעיף](solution-04.md#q7a)

<div dir="ltr">

```python
def valid_shot(shot):
```

</div>

כל פעולה היא רשימה. אם אורכה 3, שני השדות הראשונים הם מחרוזות והשלישי הוא מספר שלם. אין צורך לבדוק טיפוסים או את תוכן השם.

החזירו <code dir="ltr">True</code> רק אם ברשימה יש בדיוק שלושה איברים, סוג הפעולה הוא <code dir="ltr">&quot;hit&quot;</code> או <code dir="ltr">&quot;miss&quot;</code> והערך השלישי גדול מ־0. בכל מקרה אחר החזירו <code dir="ltr">False</code>. בשלב זה אין לבדוק את מצב המילון.

**דוגמאות לערכי החזרה**

<div dir="ltr">

```python
valid_shot(["Tal", "hit", 7])               # True
valid_shot(["Tal", "miss", 2])              # True
valid_shot(["Tal", "hit"])                  # False
valid_shot(["Tal", "miss", 2, 1])           # False
valid_shot(["Tal", "other", 4])             # False
valid_shot(["Tal", "hit", 0])               # False
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לרמזים ולתרגול](guide-04.md#q7b) · [לפתרון הסעיף](solution-04.md#q7b)

<div dir="ltr">

```python
def update_score(scores, shot):
```

</div>

הפונקציה מקבלת מילון ופעולה שעברה את הבדיקה בסעיף א. אם הפעולה בוצעה, עדכנו את המילון שהתקבל והחזירו <code dir="ltr">True</code>. אם אי אפשר לבצעה, השאירו אותו ללא שינוי והחזירו <code dir="ltr">False</code>.

<code dir="ltr">&quot;hit&quot;</code> · הוסיפו לניקוד את הנקודות שניתנו על הפגיעה. אם השחקן עדיין אינו במילון, צרו עבורו רשומה עם הנקודות שצבר בפגיעה זו.

<code dir="ltr">&quot;miss&quot;</code> · אם השחקן חסר או שהניקוד שלו כבר 0, הפעולה נכשלת. אחרת הפחיתו את הנקודות. אם התוצאה שלילית, רשמו 0 במקום התוצאה. גם איפוס כזה נחשב להצלחה.

**שלוש פעולות שמתבצעות ברצף על אותו מילון**

<div dir="ltr">

```python
scores = {"Tal": 7}
update_score(scores, ["Tal", "miss", 9])  # True   scores = {"Tal": 0}
update_score(scores, ["Tal", "miss", 1])  # False  scores = {"Tal": 0}
update_score(scores, ["Tal", "hit", 3])  # True   scores = {"Tal": 3}
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לרמזים ולתרגול](guide-04.md#q7c) · [לפתרון הסעיף](solution-04.md#q7c)

<div dir="ltr">

```python
def process_shots(shots):
```

</div>

צרו מילון ריק ועברו על הפעולות לפי הסדר. בדקו כל פעולה באמצעות <code dir="ltr">valid_shot</code> והעבירו רק פעולות תקינות אל <code dir="ltr">update_score</code>. המשיכו גם אחרי פעולה שנכשלה. החזירו את המילון הסופי.

<div dir="ltr">

```python
shots = [
    ["Tal", "hit", 7],
    ["Adi", "hit", 4],
    ["Tal", "skip", 3],
    ["Ron", "miss", 1],
    ["Adi", "miss", 6]
]
process_shots(shots)  # {"Tal": 7, "Adi": 0}
```

</div>

הפעולה <code dir="ltr">skip</code> אינה מוכרת. רון עדיין לא צבר נקודות, ולכן לא נוצרת עבורו רשומה. הניקוד של עדי יורד ל־0.

<a name="q7d"></a>

### סעיף ד · שחקנים שעברו את היעד · 10 נקודות

[לרמזים ולתרגול](guide-04.md#q7d) · [לפתרון הסעיף](solution-04.md#q7d)

<div dir="ltr">

```python
def leaders(scores, target):
```

</div>

החזירו רשימה של שמות השחקנים שהניקוד שלהם גבוה מ־<code dir="ltr">target</code>. שחקן שצבר בדיוק את ניקוד היעד אינו נכלל ברשימה.

אין לשנות את המילון. סדר השמות ברשימה אינו חשוב. אם אין התאמות, החזירו רשימה ריקה.

<div dir="ltr">

```python
leaders({"Tal": 9, "Adi": 5, "Ron": 6}, 5)
# ["Tal", "Ron"]
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לרמזים ולתרגול](guide-04.md#q7e) · [לפתרון הסעיף](solution-04.md#q7e)

הגדירו את הרשימה הבאה. קראו ל־<code dir="ltr">process_shots</code> והדפיסו את המילון שהוחזר. לאחר מכן קראו ל־<code dir="ltr">leaders</code> עם אותו מילון ועם <code dir="ltr">target = 5</code> והדפיסו את הרשימה שהוחזרה.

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
```

</div>

**בהצלחה!**

[כל המבחנים](README.md) · [למדריך התרגול](guide-04.md) · [לפתרון המלא](solution-04.md) · [מבחן להדפסה](exam-04.pdf)

</div>
