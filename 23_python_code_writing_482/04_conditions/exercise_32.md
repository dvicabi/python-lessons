<div dir="rtl">

# תרגיל 32: דירוג שלוש מועמדות: חניון

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שלושה ציונים שלמים לא שליליים.

- בחרו את הגבוה ביותר שעבר סף 8; בשוויון העדיפו את הראשון.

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
8
18
18
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 18
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
7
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
8
8
18
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
C 18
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
if best >= 8:
    print(name, best)
else:
    print("NONE")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

</div>
