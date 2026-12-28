<div dir="rtl">

# מבוא לתכנות בפייתון · נוסח ב

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-02) · [כל המבחנים](README.md) · [למדריך התרגול](guide-02.md) · [לפתרון המלא](solution-02.md) · [מבחן להדפסה](exam-02.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

**100 נקודות** · הקפידו על סדר השורות בפלט, על הזחות בקוד ועל שימוש בשמות הפונקציות הנתונים.

## חלק א · קריאת קוד והסבר · 30 נקודות

בחרו שתיים מתוך שאלות 1 עד 3. כל שאלה שווה 15 נקודות.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לרמזים ולתרגול](guide-02.md#q1) · [לפתרון השאלה](solution-02.md#q1)

<div dir="ltr">

```python
word = "cabana"
i = len(word) - 1
result = ""

while i >= 0:
    if word[i] == "a" or word[i] == "b":
        result += "*"
    else:
        result += word[i].upper()
    i -= 1

print(result)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לרמזים ולתרגול](guide-02.md#q2) · [לפתרון השאלה](solution-02.md#q2)

<div dir="ltr">

```python
values = [2, 1, 5, 0, 4, 3]
total = 0
signs = ""

for i, value in enumerate(values):
    if value > i and value % 2 == 0:
        total += value
        signs += "A"
    elif value == i:
        total += 1
        signs += "B"
    else:
        total -= 1
        signs += "C"

print(total)
print(signs)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לרמזים ולתרגול](guide-02.md#q3) · [לפתרון השאלה](solution-02.md#q3)

<div dir="ltr">

```python
def choose_words(words, letter):
    chosen = []
    for word in words:
        if word[0] == letter and word not in chosen:
            chosen.append(word)
    return chosen

names = ["sun", "sea", "sky", "sun", "rain", "Sea"]
result = choose_words(names, "s")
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

[לרמזים ולתרגול](guide-02.md#q4) · [לפתרון השאלה](solution-02.md#q4)

המשתמש מקליד <code dir="ltr">7.5</code>. איזו שורה תשמור ב־<code dir="ltr">price</code> את הערך 7.5 מטיפוס <code dir="ltr">float</code>?

**א.**

<div dir="ltr">

```python
price = int(input("Price: "))
```

</div>

**ב.**

<div dir="ltr">

```python
price = input("Price: ")
```

</div>

**ג.**

<div dir="ltr">

```python
price = int(float(input("Price: ")))
```

</div>

**ד.**

<div dir="ltr">

```python
price = float(input("Price: "))
```

</div>

<a name="q5"></a>

### שאלה 5

[לרמזים ולתרגול](guide-02.md#q5) · [לפתרון השאלה](solution-02.md#q5)

מה יודפס בשלוש שורות הפלט?

<div dir="ltr">

```python
route = "metro:bus:taxi"
parts = route.split(":")
print(parts)
print(parts[-1])
print(len(parts[0]))
```

</div>

**א.**

<div dir="ltr">

```text
['metro', 'bus', 'taxi']
metro
5
```

</div>

**ב.**

<div dir="ltr">

```text
['metro', 'bus', 'taxi']
taxi
5
```

</div>

**ג.**

<div dir="ltr">

```text
['metro', 'bus', 'taxi']
taxi
4
```

</div>

**ד.**

<div dir="ltr">

```text
['metro:bus:taxi']
metro:bus:taxi
14
```

</div>

<a name="q6"></a>

### שאלה 6

[לרמזים ולתרגול](guide-02.md#q6) · [לפתרון השאלה](solution-02.md#q6)

מה תדפיס הלולאה?

<div dir="ltr">

```python
n = 17
while n > 5:
    n -= 4
    print(n)
```

</div>

**א.**

<div dir="ltr">

```text
13
9
5
```

</div>

**ב.**

<div dir="ltr">

```text
17
13
9
```

</div>

**ג.**

<div dir="ltr">

```text
13
9
```

</div>

**ד.**

<div dir="ltr">

```text
17
13
9
5
```

</div>

## חלק ג · כתיבת קוד · 50 נקודות

<a name="q7"></a>

### שאלה 7 · תוצאות במרוץ נגד השעון

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לרמזים ולתרגול](guide-02.md#q7) · [לפתרון השאלה](solution-02.md#q7)

ענו על כל חמשת הסעיפים בפייתון 3. השתמשו בחתימות הנתונות, בשמות ברורים ובהזחות נכונות. אין להשתמש במחלקות. אין צורך בקלט מהמשתמש.

במסלול ריצה כל מתחרה יכול לבצע כמה ניסיונות. המילון מקשר בין שם המתחרה לזמן הרשמי הנוכחי שלו בשניות. זמן קצר יותר הוא תוצאה טובה יותר.

**מבנה הפעולה**

<div dir="ltr">

```text
[runner, action, seconds]
```

</div>

שם המתחרה הוא מחרוזת והזמן נמדד בשניות שלמות. לדוגמה, נועה סיימה ריצה ב־60 שניות ואז נוספו לזמנה 2 שניות עונש.

<div dir="ltr">

```python
["Noa", "run", 60]
["Noa", "penalty", 2]
```

</div>

<a name="q7a"></a>

### סעיף א · בדיקת תקינות של פעולה · 10 נקודות

[לרמזים ולתרגול](guide-02.md#q7a) · [לפתרון הסעיף](solution-02.md#q7a)

<div dir="ltr">

```python
def valid_result(event):
```

</div>

כל פעולה היא רשימה. אם אורכה 3, שני השדות הראשונים הם מחרוזות והשלישי הוא מספר שלם. אין צורך לבדוק טיפוסים או את תוכן השם.

החזירו <code dir="ltr">True</code> רק אם ברשימה יש בדיוק שלושה איברים, סוג הפעולה הוא <code dir="ltr">&quot;run&quot;</code> או <code dir="ltr">&quot;penalty&quot;</code> והערך השלישי גדול מ־0. בכל מקרה אחר החזירו <code dir="ltr">False</code>. בשלב זה אין לבדוק את מצב המילון.

**דוגמאות לערכי החזרה**

<div dir="ltr">

```python
valid_result(["Noa", "run", 60])            # True
valid_result(["Noa", "penalty", 2])         # True
valid_result(["Noa", "run"])                # False
valid_result(["Noa", "penalty", 2, 1])      # False
valid_result(["Noa", "other", 4])           # False
valid_result(["Noa", "run", 0])             # False
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לרמזים ולתרגול](guide-02.md#q7b) · [לפתרון הסעיף](solution-02.md#q7b)

<div dir="ltr">

```python
def update_time(times, event):
```

</div>

הפונקציה מקבלת מילון ופעולה שעברה את הבדיקה בסעיף א. אם הפעולה בוצעה, עדכנו את המילון שהתקבל והחזירו <code dir="ltr">True</code>. אם אי אפשר לבצעה, השאירו אותו ללא שינוי והחזירו <code dir="ltr">False</code>.

<code dir="ltr">&quot;run&quot;</code> · למתחרה חדש שמרו את זמן הריצה. למתחרה קיים החליפו את הזמן רק אם הריצה קצרה מהזמן הרשמי הנוכחי. זמן שווה או ארוך יותר אינו מתקבל.

<code dir="ltr">&quot;penalty&quot;</code> · הוסיפו את שניות העונש לזמן הרשמי רק אם המתחרה כבר במילון. את הריצה הבאה משווים לזמן המעודכן, כולל העונש.

**שלוש פעולות שמתבצעות ברצף על אותו מילון**

<div dir="ltr">

```python
times = {"Noa": 60}
update_time(times, ["Noa", "run", 60])  # False  times = {"Noa": 60}
update_time(times, ["Noa", "penalty", 4])  # True   times = {"Noa": 64}
update_time(times, ["Noa", "run", 62])  # True   times = {"Noa": 62}
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לרמזים ולתרגול](guide-02.md#q7c) · [לפתרון הסעיף](solution-02.md#q7c)

<div dir="ltr">

```python
def process_results(events):
```

</div>

צרו מילון ריק ועברו על הפעולות לפי הסדר. בדקו כל פעולה באמצעות <code dir="ltr">valid_result</code> והעבירו רק פעולות תקינות אל <code dir="ltr">update_time</code>. המשיכו גם אחרי פעולה שנכשלה. החזירו את המילון הסופי.

<div dir="ltr">

```python
events = [
    ["Noa", "run", 60],
    ["Dan", "run", 54],
    ["Dan", "skip", 1],
    ["Noa", "run", 63],
    ["Dan", "penalty", 2]
]
process_results(events)  # {"Noa": 60, "Dan": 56}
```

</div>

הפעולה <code dir="ltr">skip</code> אינה מוכרת. הריצה השנייה של נועה איטית יותר, ולכן זמנה נשמר. דן מקבל שתי שניות עונש.

<a name="q7d"></a>

### סעיף ד · העפלה לשלב הבא · 10 נקודות

[לרמזים ולתרגול](guide-02.md#q7d) · [לפתרון הסעיף](solution-02.md#q7d)

<div dir="ltr">

```python
def qualifiers(times, limit):
```

</div>

החזירו רשימה של שמות המתחרים שזמנם הרשמי אינו עולה על <code dir="ltr">limit</code> שניות. גם מי שסיים בדיוק בזמן הסף עולה לשלב הבא.

אין לשנות את המילון. סדר השמות ברשימה אינו חשוב. אם אין התאמות, החזירו רשימה ריקה.

<div dir="ltr">

```python
qualifiers({"Noa": 59, "Dan": 63, "Gal": 60}, 60)
# ["Noa", "Gal"]
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לרמזים ולתרגול](guide-02.md#q7e) · [לפתרון הסעיף](solution-02.md#q7e)

הגדירו את הרשימה הבאה. קראו ל־<code dir="ltr">process_results</code> והדפיסו את המילון שהוחזר. לאחר מכן קראו ל־<code dir="ltr">qualifiers</code> עם אותו מילון ועם <code dir="ltr">limit = 60</code> והדפיסו את הרשימה שהוחזרה.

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
```

</div>

**בהצלחה!**

[כל המבחנים](README.md) · [למדריך התרגול](guide-02.md) · [לפתרון המלא](solution-02.md) · [מבחן להדפסה](exam-02.pdf)

</div>
