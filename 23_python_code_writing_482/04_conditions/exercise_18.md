<div dir="rtl">

# תרגיל 18: בחירה בין ספקים: מעבדה

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שני מחירים שלמים חיוביים ושני זמני אספקה שלמים חיוביים, בסדר `price_a`,`time_a`,`price_b`,`time_b`.

- בחרו במחיר הנמוך יותר מבין ספקים שזמנם עד 15; בשוויון מחיר העדיפו `A`.

- אם שניהם מאחרים הדפיסו `NONE`.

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
15
6
16
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A 8
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
8
15
8
15
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A 8
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
8
16
5
17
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
pa = int(input())
ta = int(input())
pb = int(input())
tb = int(input())
if ta > 15 and tb > 15:
    print("NONE")
elif ta <= 15 and (tb > 15 or pa <= pb):
    print("A", pa)
else:
    print("B", pb)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

</div>
