<div dir="rtl">

# תרגיל 30: יכולת רכישה

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב, מחיר חיובי וכמות רצויה שמובטח שהתקציב מספיק לה.

- הדפיסו יתרה, כמות מרבית שניתן היה לקנות והפרש מהכמות הרצויה.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
100
19
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
24 5 1
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
40
10
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 4 0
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
budget = int(input())
price = int(input())
qty = int(input())
left = budget - price * qty
maximum = budget // price
print(left, maximum, maximum - qty)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

</div>
