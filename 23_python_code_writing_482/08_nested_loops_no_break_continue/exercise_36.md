<div dir="rtl">

# תרגיל 36: רצף ימים עם מגבלה ד

**נושא:** לולאות מקוננות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר ימים ומספר אירועים בכל יום.

- בכל אירוע קלטו שינוי מלאי שלם.

- המלאי מתחיל ב-6; קבלו שינוי רק כאשר המלאי המוצע בין 0 ל-30 כולל.

- הדפיסו מלאי בסוף כל יום ומספר שינויים שאושרו בו.

- חשבו דחיות מצטברות.

- השתמשו ב-`for` חיצוני וב-`while` פנימי.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
2
3
30
1
-6
5
0
-30
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 1 2
1 6 2
REJECTED 2
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 6 0
REJECTED 0
```

</div>

---

## פתרון לדוגמה

כתבו והריצו את הפתרון שלכם בקובץ Python נפרד לפני פתיחת הפתרון.

<details>

<summary>לחצו להצגת הפתרון</summary>

<div dir="ltr">

<!-- EXAMPLE SOLUTION START -->

```python
days = int(input())
events = int(input())
stock = 6
rejected = 0
for day in range(days):
    i = 0
    accepted = 0
    while i < events:
        change = int(input())
        proposed = stock + change
        if proposed >= 0 and proposed <= 30:
            stock = proposed
            accepted += 1
        else:
            rejected += 1
        i += 1
    print(day, stock, accepted)
print("REJECTED", rejected)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

</div>
