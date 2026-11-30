<div dir="rtl">

# תרגיל 38: חיפוש ראשון בתנאי: מעבדה

**נושא:** לולאות `while`

**מקבץ:** אתגר

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` ולאחריו `n` מספרים.

- הדפיסו את אינדקס הערך הראשון שמתחלק ב-2 וגם לפחות 6, או -1 אם אין.

- ספרו גם את כל הערכים המתאימים.

- חובה לקרוא את כל `n` הערכים ללא יציאה מוקדמת.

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
1
12
13
14
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 2
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
3
0
1
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
-1 0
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
first = -1
count = 0
while i < n:
    value = int(input())
    if value >= 6 and value % 2 == 0:
        count += 1
        if first == -1:
            first = i
    i += 1
print(first, count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

</div>
