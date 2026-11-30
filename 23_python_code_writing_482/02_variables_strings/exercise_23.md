<div dir="rtl">

# תרגיל 23: מסגרת מחוזקת

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_22.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_24.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תו, מספר חזרות חיובי ומילה.

- הקיפו את המילה בשני פסים באורך שנקלט והדפיסו גם אורך.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
#
2
OK
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
##OK##
6
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
=
3
Go
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
===Go===
8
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
symbol = input()
count = int(input())
word = input()
border = symbol * count
line = border + word + border
print(line)
print(len(line))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_22.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_24.md)

</div>
