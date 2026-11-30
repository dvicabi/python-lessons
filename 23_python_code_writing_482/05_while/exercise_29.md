<div dir="rtl">

# תרגיל 29: רצף הצלחות: חנות

**נושא:** לולאות `while`

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` ולאחריו `n` מדידות שלמות.

- הצלחה היא ערך לפחות 10.

- באמצעות `while` חשבו את אורך רצף ההצלחות הארוך ביותר; כשל מאפס רצף.

- הדפיסו שיא ורצף בסוף.

## הגבלות

השתמשו ב-`while` ובתנאים, לא ב-`for` או במבני נתונים.

סיום באמצעות תנאי הלולאה.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
6
10
11
9
20
20
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
3 3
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
0 0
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
i = 0
streak = 0
best = 0
while i < n:
    value = int(input())
    if value >= 10:
        streak += 1
        if streak > best:
            best = streak
    else:
        streak = 0
    i += 1
print(best, streak)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
