<div dir="rtl">

# תרגיל 14: קיצון ראשון: מעבדה

**נושא:** לולאות `for`

**מקבץ:** בינוני

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` חיובי ולאחריו `n` מספרים.

- מצאו את הערך הגדול ביותר ואת האינדקס הראשון שלו, בלי `max` או רשימות.

- חשבו גם כמה ערכים לפחות 6.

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
6
15
15
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
15 1 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
3
-5
-2
-4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
-2 1 0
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
best = 0
index = -1
hits = 0
for i in range(n):
    value = int(input())
    if index == -1 or value > best:
        best = value
        index = i
    if value >= 6:
        hits += 1
print(best, index, hits)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

</div>
