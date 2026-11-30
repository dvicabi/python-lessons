<div dir="rtl">

# תרגיל 08: טווח חוקי: חניון

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_07.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_09.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו ערך שלם.

- הדפיסו `LOW` אם הוא קטן מ-8, `OK` אם בין 8 ל-18 כולל, ו-`HIGH` מעל 18.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
18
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
19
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
7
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
if value < 8:
    print("LOW")
elif value <= 18:
    print("OK")
else:
    print("HIGH")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_07.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_09.md)

</div>
