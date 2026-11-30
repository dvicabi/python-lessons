<div dir="rtl">

# תרגיל 24: פירוק ספרות: חניון

**נושא:** לולאות `while`

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר חיובי.

- באמצעות `while` ללא המרה למחרוזת, ספרו כמה מספרותיו לפחות 5 וחשבו את סכומן.

- הדפיסו גם את מספר הספרות הכולל.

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
58306
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
5 3 19
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 1 5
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
number = int(input())
count = 0
hits = 0
total = 0
while number > 0:
    digit = number % 10
    if digit >= 5:
        hits += 1
        total += digit
    count += 1
    number = number // 10
print(count, hits, total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

</div>
