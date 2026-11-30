<div dir="rtl">

# תרגיל 14: הגעה ליעד: מעבדה

**נושא:** לולאות `while`

**מקבץ:** בינוני

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו סכום התחלתי לא שלילי ויעד לא שלילי.

- בכל סבב הוסיפו 4 עד שהסכום מגיע לפחות ליעד.

- הדפיסו מספר סבבים וסכום סופי.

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
1
12
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
3 13
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 5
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
total = int(input())
target = int(input())
steps = 0
while total < target:
    total += 4
    steps += 1
print(steps, total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

</div>
