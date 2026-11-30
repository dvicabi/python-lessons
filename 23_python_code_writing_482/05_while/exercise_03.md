<div dir="rtl">

# תרגיל 03: ספירה מתקדמת: מחסן

**נושא:** לולאות `while`

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו גבול לא שלילי.

- באמצעות `while` הדפיסו את כל הכפולות החיוביות של 4 שאינן עוברות את הגבול, כל אחת בשורה; בסוף הדפיסו `COUNT` ומספר הערכים.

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
16
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
4
8
12
16
COUNT 4
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
3
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
COUNT 0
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
limit = int(input())
x = 4
count = 0
while x <= limit:
    print(x)
    count += 1
    x += 4
print("COUNT", count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

</div>
