<div dir="rtl">

# תרגיל 24: פסים עם מפריד

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תו ושני מספרים חיוביים.

- צרו פס מכל מספר וחברו באמצעות |.

- הדפיסו תוצאה ואורך.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
-
2
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
--|-----
8
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
*
1
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
*|**
4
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
a = int(input())
b = int(input())
line = symbol * a + "|" + symbol * b
print(line)
print(len(line))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

</div>
