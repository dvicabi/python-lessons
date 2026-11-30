<div dir="rtl">

# תרגיל 11: חלוקה עם כלל כפול: מחסן

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר שלם.

- אם הוא מתחלק גם ב-8 וגם ב-4, הדפיסו `BOTH`.

- אם רק ב-8, הדפיסו `FIRST`; אם רק ב-4, `SECOND`; אחרת `NONE`.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
32
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
BOTH
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
8
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
BOTH
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE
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
a = n % 8 == 0
b = n % 4 == 0
if a and b:
    print("BOTH")
elif a:
    print("FIRST")
elif b:
    print("SECOND")
else:
    print("NONE")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

</div>
