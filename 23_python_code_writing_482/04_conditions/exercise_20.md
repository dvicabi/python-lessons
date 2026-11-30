<div dir="rtl">

# תרגיל 20: בחירה בין ספקים: חניון

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שני מחירים שלמים חיוביים ושני זמני אספקה שלמים חיוביים, בסדר `price_a`,`time_a`,`price_b`,`time_b`.

- בחרו במחיר הנמוך יותר מבין ספקים שזמנם עד 18; בשוויון מחיר העדיפו `A`.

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
18
6
19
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
18
8
18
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
19
5
20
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
if ta > 18 and tb > 18:
    print("NONE")
elif ta <= 18 and (tb > 18 or pa <= pb):
    print("A", pa)
else:
    print("B", pb)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

</div>
