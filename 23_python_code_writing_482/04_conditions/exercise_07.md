<div dir="rtl">

# תרגיל 07: טווח חוקי: מחסן

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_06.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_08.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו ערך שלם.

- הדפיסו `LOW` אם הוא קטן מ-12, `OK` אם בין 12 ל-30 כולל, ו-`HIGH` מעל 30.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
30
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
OK
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
31
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
HIGH
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
11
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
LOW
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
value = int(input())
if value < 12:
    print("LOW")
elif value <= 30:
    print("OK")
else:
    print("HIGH")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_06.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_08.md)

</div>
