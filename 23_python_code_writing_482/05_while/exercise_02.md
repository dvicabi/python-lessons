<div dir="rtl">

# תרגיל 02: ספירה מתקדמת: מעבדה

**נושא:** לולאות `while`

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו גבול לא שלילי.

- באמצעות `while` הדפיסו את כל הכפולות החיוביות של 2 שאינן עוברות את הגבול, כל אחת בשורה; בסוף הדפיסו `COUNT` ומספר הערכים.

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
8
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2
4
6
8
COUNT 4
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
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
x = 2
count = 0
while x <= limit:
    print(x)
    count += 1
    x += 2
print("COUNT", count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

</div>
