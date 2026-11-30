<div dir="rtl">

# תרגיל 09: עלות הזמנה: קופה

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחיר ליחידה, כמות ודמי משלוח (שלמים לא שליליים).

- חשבו מחיר מוצרים וסך לתשלום.

- הדפיסו שניהם.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
12
7
3
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Subtotal: 84
Total: 87
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
0
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Subtotal: 0
Total: 5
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
price = int(input())
qty = int(input())
fee = int(input())
subtotal = price * qty
print("Subtotal:", subtotal)
print("Total:", subtotal + fee)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

</div>
