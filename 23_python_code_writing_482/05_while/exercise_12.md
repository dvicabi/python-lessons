<div dir="rtl">

# תרגיל 12: צבירת ערכים: חניון

**נושא:** לולאות `while`

**מקבץ:** בינוני

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו כמות `n` לא שלילית ולאחריה `n` מספרים שלמים.

- באמצעות `while` ספרו כמה מהם לפחות 8, וחשבו סכום רק של אלו.

- הדפיסו כמות וסכום.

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
5
7
8
18
0
9
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
3 35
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
count = 0
total = 0
while i < n:
    value = int(input())
    if value >= 8:
        count += 1
        total += value
    i += 1
print(count, total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

</div>
