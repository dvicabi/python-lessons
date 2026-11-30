<div dir="rtl">

# תרגיל 29: דירוג שלוש מועמדות: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שלושה ציונים שלמים לא שליליים.

- בחרו את הגבוה ביותר שעבר סף 10; בשוויון העדיפו את הראשון.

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
10
20
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 20
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
9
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
10
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
C 20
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
if best >= 10:
    print(name, best)
else:
    print("NONE")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
