<div dir="rtl">

# תרגיל 02: מאזן הכנסות והוצאות

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו הכנסה והוצאה שלמות.

- הדפיסו יתרה, הוצאה כפולה ושחזור הכנסה.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
19
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
15 8
19
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
8
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
-3 16
5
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
income = int(input())
expense = int(input())
left = income - expense
print(left, expense * 2)
print(left + expense)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

</div>
