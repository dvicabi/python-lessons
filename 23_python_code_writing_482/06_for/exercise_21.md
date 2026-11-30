<div dir="rtl">

# תרגיל 21: סכום לסירוגין: חנות

**נושא:** לולאות `for`

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_20.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי ולאחריו `n` ערכים.

- במיקום זוגי (אינדקס 0,2...) הוסיפו את הערך כפול 3; במיקום אי זוגי הפחיתו את הערך.

- הציגו ניקוד מצטבר אחרי כל ערך.

## הגבלות

השתמשו ב-`for` וב-`range` לפי הצורך; ללא `while`, רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
4
10
3
5
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
30
27
42
22
FINAL 22
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
FINAL 0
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
n = int(input())
score = 0
for i in range(n):
    value = int(input())
    if i % 2 == 0:
        score += value * 3
    else:
        score -= value
    print(score)
print("FINAL", score)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_20.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

</div>
