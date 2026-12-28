<div dir="rtl">

# מבוא לתכנות בפייתון · נוסח ג

[לתרגול ובדיקה באתר](https://python-exam-center.vercel.app/#intro-03) · [כל המבחנים](README.md) · [למדריך התרגול](guide-03.md) · [לפתרון המלא](solution-03.md) · [מבחן להדפסה](exam-03.pdf)

[שאלה 1](#q1) · [שאלה 2](#q2) · [שאלה 3](#q3) · [שאלה 4](#q4) · [שאלה 5](#q5) · [שאלה 6](#q6) · [שאלה 7](#q7)

**100 נקודות** · הקפידו על סדר השורות בפלט, על הזחות בקוד ועל שימוש בשמות הפונקציות הנתונים.

## חלק א · קריאת קוד והסבר · 30 נקודות

בחרו שתיים מתוך שאלות 1 עד 3. כל שאלה שווה 15 נקודות.

<a name="q1"></a>

### שאלה 1 · מחרוזות ולולאות

[לרמזים ולתרגול](guide-03.md#q1) · [לפתרון השאלה](solution-03.md#q1)

<div dir="ltr">

```python
text = "balloon"
result = ""
i = 0

while i < len(text):
    if i == 0 or text[i] != text[i - 1]:
        result += text[i].upper()
    else:
        result += "-"
    i += 1

print(result)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q2"></a>

### שאלה 2 · מעקב אחר תנאים

[לרמזים ולתרגול](guide-03.md#q2) · [לפתרון השאלה](solution-03.md#q2)

<div dir="ltr">

```python
words = ["sun", "to", "map", "bird", "a", "road"]
score = 0
marks = ""

for i, word in enumerate(words):
    if i % 2 == 0 and len(word) == 3:
        score += 3
        marks += "T"
    elif len(word) < 3:
        score -= 1
        marks += "S"
    else:
        marks += "X"

print(score)
print(marks)
```

</div>

**א.** כתבו את הפלט המדויק, תוך שמירה על סדר השורות. (7 נקודות)

**ב.** הסבירו את מטרת התוכנית במילים שלכם. תארו את הכלל שהיא מיישמת. (8 נקודות)

<a name="q3"></a>

### שאלה 3 · פונקציות ורשימות

[לרמזים ולתרגול](guide-03.md#q3) · [לפתרון השאלה](solution-03.md#q3)

<div dir="ltr">

```python
def choose_numbers(numbers, divisor):
    result = []
    for n in numbers:
        if n % divisor == 0 and n not in result:
            result.append(n)
    return result

values = [9, 4, 6, 9, 0, 5, 6]
answer = choose_numbers(values, 3)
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

[לרמזים ולתרגול](guide-03.md#q4) · [לפתרון השאלה](solution-03.md#q4)

המשתמש מקליד <code dir="ltr">007</code>. איזו שורה תשמור ב־<code dir="ltr">code</code> את המחרוזת <code dir="ltr">&quot;007&quot;</code> בדיוק?

**א.**

<div dir="ltr">

```python
code = input("Code: ")
```

</div>

**ב.**

<div dir="ltr">

```python
code = str(int(input("Code: ")))
```

</div>

**ג.**

<div dir="ltr">

```python
code = int(input("Code: "))
```

</div>

**ד.**

<div dir="ltr">

```python
code = float(input("Code: "))
```

</div>

<a name="q5"></a>

### שאלה 5

[לרמזים ולתרגול](guide-03.md#q5) · [לפתרון השאלה](solution-03.md#q5)

מה יודפס בשלוש שורות הפלט?

<div dir="ltr">

```python
line = "tea,coffee,juice"
items = line.split(",")
print(items)
print(items[0])
print(len(items[1]))
```

</div>

**א.**

<div dir="ltr">

```text
['tea', 'coffee', 'juice']
coffee
6
```

</div>

**ב.**

<div dir="ltr">

```text
['tea', 'coffee', 'juice']
tea
3
```

</div>

**ג.**

<div dir="ltr">

```text
['tea', 'coffee', 'juice']
tea
6
```

</div>

**ד.**

<div dir="ltr">

```text
['tea', 'coffee', 'juice']
tea
5
```

</div>

<a name="q6"></a>

### שאלה 6

[לרמזים ולתרגול](guide-03.md#q6) · [לפתרון השאלה](solution-03.md#q6)

מה תדפיס הלולאה?

<div dir="ltr">

```python
n = 1
while n < 15:
    print(n)
    n = 2 * n + 1
```

</div>

**א.**

<div dir="ltr">

```text
1
3
7
15
```

</div>

**ב.**

<div dir="ltr">

```text
1
3
7
```

</div>

**ג.**

<div dir="ltr">

```text
3
7
15
```

</div>

**ד.**

<div dir="ltr">

```text
1
2
4
8
```

</div>

## חלק ג · כתיבת קוד · 50 נקודות

<a name="q7"></a>

### שאלה 7 · רישום לסדנאות

[סעיף א](#q7a) · [סעיף ב](#q7b) · [סעיף ג](#q7c) · [סעיף ד](#q7d) · [סעיף ה](#q7e)

[לרמזים ולתרגול](guide-03.md#q7) · [לפתרון השאלה](solution-03.md#q7)

ענו על כל חמשת הסעיפים בפייתון 3. השתמשו בחתימות הנתונות, בשמות ברורים ובהזחות נכונות. אין להשתמש במחלקות. אין צורך בקלט מהמשתמש.

מרכז קהילתי פותח סדנאות ומקבל בקשות לרישום קבוצתי. המילון מקשר בין שם הסדנה למספר המקומות הפנויים בה. כל סדנה יכולה להיפתח פעם אחת בלבד.

**מבנה הפעולה**

<div dir="ltr">

```text
[action, workshop, seats]
```

</div>

שם הסדנה הוא מחרוזת ומספר המקומות הוא מספר שלם. לדוגמה, בסדנת ציור נפתחו 8 מקומות ונרשמה קבוצה של 2 משתתפים.

<div dir="ltr">

```python
["open", "Art", 8]
["join", "Art", 2]
```

</div>

<a name="q7a"></a>

### סעיף א · בדיקת תקינות של פעולה · 10 נקודות

[לרמזים ולתרגול](guide-03.md#q7a) · [לפתרון הסעיף](solution-03.md#q7a)

<div dir="ltr">

```python
def valid_request(request):
```

</div>

כל פעולה היא רשימה. אם אורכה 3, שני השדות הראשונים הם מחרוזות והשלישי הוא מספר שלם. אין צורך לבדוק טיפוסים או את תוכן השם.

החזירו <code dir="ltr">True</code> רק אם ברשימה יש בדיוק שלושה איברים, סוג הפעולה הוא <code dir="ltr">&quot;open&quot;</code> או <code dir="ltr">&quot;join&quot;</code> והערך השלישי גדול מ־0. בכל מקרה אחר החזירו <code dir="ltr">False</code>. בשלב זה אין לבדוק את מצב המילון.

**דוגמאות לערכי החזרה**

<div dir="ltr">

```python
valid_request(["open", "Art", 8])           # True
valid_request(["join", "Art", 2])           # True
valid_request(["open", "Art"])              # False
valid_request(["join", "Art", 2, 1])        # False
valid_request(["other", "Art", 4])          # False
valid_request(["open", "Art", 0])           # False
```

</div>

<a name="q7b"></a>

### סעיף ב · עדכון המילון · 15 נקודות

[לרמזים ולתרגול](guide-03.md#q7b) · [לפתרון הסעיף](solution-03.md#q7b)

<div dir="ltr">

```python
def update_seats(free, request):
```

</div>

הפונקציה מקבלת מילון ופעולה שעברה את הבדיקה בסעיף א. אם הפעולה בוצעה, עדכנו את המילון שהתקבל והחזירו <code dir="ltr">True</code>. אם אי אפשר לבצעה, השאירו אותו ללא שינוי והחזירו <code dir="ltr">False</code>.

<code dir="ltr">&quot;open&quot;</code> · פתחו סדנה עם מספר המקומות הנתון רק אם שמה עדיין אינו במילון. אם הסדנה כבר קיימת, הפתיחה נכשלת גם כשלא נותרו בה מקומות.

<code dir="ltr">&quot;join&quot;</code> · רשמו את כל הקבוצה והפחיתו את גודלה ממספר המקומות הפנויים רק אם הסדנה קיימת ויש מקום לכולם. אם הסדנה מתמלאת, השאירו את הערך 0 במילון.

**שלוש פעולות שמתבצעות ברצף על אותו מילון**

<div dir="ltr">

```python
free = {"Art": 8}
update_seats(free, ["open", "Art", 6])  # False  free = {"Art": 8}
update_seats(free, ["join", "Art", 3])  # True   free = {"Art": 5}
update_seats(free, ["join", "Art", 6])  # False  free = {"Art": 5}
```

</div>

<a name="q7c"></a>

### סעיף ג · עיבוד סדרת פעולות · 10 נקודות

[לרמזים ולתרגול](guide-03.md#q7c) · [לפתרון הסעיף](solution-03.md#q7c)

<div dir="ltr">

```python
def process_requests(requests):
```

</div>

צרו מילון ריק ועברו על הפעולות לפי הסדר. בדקו כל פעולה באמצעות <code dir="ltr">valid_request</code> והעבירו רק פעולות תקינות אל <code dir="ltr">update_seats</code>. המשיכו גם אחרי פעולה שנכשלה. החזירו את המילון הסופי.

<div dir="ltr">

```python
requests = [
    ["open", "Art", 8],
    ["open", "Music", 5],
    ["leave", "Art", 1],
    ["join", "Music", 7],
    ["join", "Art", 3]
]
process_requests(requests)  # {"Art": 5, "Music": 5}
```

</div>

הפעולה <code dir="ltr">leave</code> אינה מוכרת. בסדנת המוזיקה אין מקום לכל הקבוצה. הרישום לסדנת הציור מתבצע כרגיל.

<a name="q7d"></a>

### סעיף ד · סדנאות שעומדות להתמלא · 10 נקודות

[לרמזים ולתרגול](guide-03.md#q7d) · [לפתרון הסעיף](solution-03.md#q7d)

<div dir="ltr">

```python
def almost_full(free, threshold):
```

</div>

החזירו רשימה של שמות הסדנאות שבהן מספר המקומות הפנויים קטן מ־<code dir="ltr">threshold</code>. סדנה שמספר המקומות הפנויים בה שווה לסף אינה נכללת ברשימה.

אין לשנות את המילון. סדר השמות ברשימה אינו חשוב. אם אין התאמות, החזירו רשימה ריקה.

<div dir="ltr">

```python
almost_full({"Art": 0, "Music": 3, "Yoga": 2}, 3)
# ["Art", "Yoga"]
```

</div>

<a name="q7e"></a>

### סעיף ה · התוכנית הראשית · 5 נקודות

[לרמזים ולתרגול](guide-03.md#q7e) · [לפתרון הסעיף](solution-03.md#q7e)

הגדירו את הרשימה הבאה. קראו ל־<code dir="ltr">process_requests</code> והדפיסו את המילון שהוחזר. לאחר מכן קראו ל־<code dir="ltr">almost_full</code> עם אותו מילון ועם <code dir="ltr">threshold = 3</code> והדפיסו את הרשימה שהוחזרה.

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
```

</div>

**בהצלחה!**

[כל המבחנים](README.md) · [למדריך התרגול](guide-03.md) · [לפתרון המלא](solution-03.md) · [מבחן להדפסה](exam-03.pdf)

</div>
