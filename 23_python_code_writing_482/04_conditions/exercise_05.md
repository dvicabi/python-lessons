<div dir="rtl">

# תרגיל 05: טווח חוקי: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_04.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_06.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו ערך שלם.

- הדפיסו `LOW` אם הוא קטן מ-10, `OK` אם בין 10 ל-20 כולל, ו-`HIGH` מעל 20.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
20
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
21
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
9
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
if value < 10:
    print("LOW")
elif value <= 20:
    print("OK")
else:
    print("HIGH")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_04.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_06.md)

</div>
