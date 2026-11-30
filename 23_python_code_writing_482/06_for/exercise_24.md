<div dir="rtl">

# תרגיל 24: סכום לסירוגין: חניון

**נושא:** לולאות `for`

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי ולאחריו `n` ערכים.

- במיקום זוגי (אינדקס 0,2...) הוסיפו את הערך כפול 5; במיקום אי זוגי הפחיתו את הערך.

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
8
5
6
18
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
40
35
65
47
FINAL 47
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
        score += value * 5
    else:
        score -= value
    print(score)
print("FINAL", score)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

</div>
