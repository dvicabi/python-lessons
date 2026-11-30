<div dir="rtl">

# תרגיל 29: תקציב וחיסכון: קופה

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב, מחיר יחידה וכמות.

- חשבו עלות כוללת, יתרה, וכמה יחידות נוספות ניתן לרכוש מהיתרה.

- מובטח שתקציב מספיק ומחיר חיובי.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
99
12
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Spent: 84
Left: 15
Extra: 1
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
Spent: 40
Left: 0
Extra: 0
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
spent = price * qty
left = budget - spent
print("Spent:", spent)
print("Left:", left)
print("Extra:", left // price)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
