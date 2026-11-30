<div dir="rtl">

# תרגיל 31: דירוג שלוש מועמדות: מחסן

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שלושה ציונים שלמים לא שליליים.

- בחרו את הגבוה ביותר שעבר סף 12; בשוויון העדיפו את הראשון.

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
12
30
30
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 30
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
11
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
12
12
30
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
C 30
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
if best >= 12:
    print(name, best)
else:
    print("NONE")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

</div>
