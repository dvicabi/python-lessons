<div dir="rtl">

# תרגיל 12: השוואת דמי משלוח

**נושא:** פעולות חשבון

**מקבץ:** בינוני

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחיר וכמות ודמי משלוח לשני יעדים.

- הדפיסו עלות מוצרים, שתי הצעות מחיר והפרש ראשון פחות שני.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
34
2
9
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
68
77 72 5
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
3
2
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
15
17 17 0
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
fee_a = int(input())
fee_b = int(input())
subtotal = price * qty
a = subtotal + fee_a
b = subtotal + fee_b
print(subtotal)
print(a, b, a - b)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

</div>
