<div dir="rtl">

# תרגיל 21: מכירת יחידות: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_20.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מלאי, כמות מבוקשת ותשלום שלם לא שלילי.

- מחיר יחידה 3.

- כמות לא חיובית נדחית `INVALID`, כמות מעל המלאי `STOCK`, תשלום חסר `FUNDS`; אחרת `OK`, מפחיתים מלאי ומדפיסים עודף.

- בדחייה מלאי לא משתנה ומחזירים תשלום מלא.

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
10
30
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
OK 0 0
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
10
29
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
FUNDS 10 29
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
10
11
33
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
STOCK 10 33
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
stock = int(input())
qty = int(input())
paid = int(input())
refund = paid
if qty <= 0:
    status = "INVALID"
elif qty > stock:
    status = "STOCK"
elif paid < qty * 3:
    status = "FUNDS"
else:
    status = "OK"
    stock -= qty
    refund = paid - qty * 3
print(status, stock, refund)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_20.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

</div>
