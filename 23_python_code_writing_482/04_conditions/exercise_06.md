<div dir="rtl">

# תרגיל 06: טווח חוקי: מעבדה

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו ערך שלם.

- הדפיסו `LOW` אם הוא קטן מ-6, `OK` אם בין 6 ל-15 כולל, ו-`HIGH` מעל 15.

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
OK
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
16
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
5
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
if value < 6:
    print("LOW")
elif value <= 15:
    print("OK")
else:
    print("HIGH")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

</div>
