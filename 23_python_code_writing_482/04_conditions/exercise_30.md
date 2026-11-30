<div dir="rtl">

# תרגיל 30: דירוג שלוש מועמדות: מעבדה

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שלושה ציונים שלמים לא שליליים.

- בחרו את הגבוה ביותר שעבר סף 6; בשוויון העדיפו את הראשון.

- הדפיסו את שם המועמד `A`/`B`/`C` ואת הציון, או `NONE` אם אף אחד לא עבר.

- בלי רשימות או `max`.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
6
15
15
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 15
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
0
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
6
6
15
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
C 15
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
a = int(input())
b = int(input())
c = int(input())
best = a
name = "A"
if b > best:
    best = b
    name = "B"
if c > best:
    best = c
    name = "C"
if best >= 6:
    print(name, best)
else:
    print("NONE")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

</div>
