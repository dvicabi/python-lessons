<div dir="rtl">

# תרגיל 09: חלוקה עם כלל כפול: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר שלם.

- אם הוא מתחלק גם ב-5 וגם ב-3, הדפיסו `BOTH`.

- אם רק ב-5, הדפיסו `FIRST`; אם רק ב-3, `SECOND`; אחרת `NONE`.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
15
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
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
FIRST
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
a = n % 5 == 0
b = n % 3 == 0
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

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

</div>
