<div dir="rtl">

# תרגיל 37: מעקב מלאי רב-שלבי: קופה

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מלאי ראשוני, כמות שנכנסה, כמות שנמכרה, וקיבולת ארגז.

- מובטח שמלאי סופי אינו שלילי וקיבולת חיובית.

- עדכנו מלאי בשני שלבים, חשבו ארגזים מלאים ושארית, והדפיסו בדיקת מאזן מול הנתונים המקוריים.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
84
12
21
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Received: 96
Stock: 75
10 5
Check: 84
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
5
15
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Received: 15
Stock: 0
0 0
Check: 10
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
initial = int(input())
received = int(input())
sold = int(input())
capacity = int(input())
stock = initial + received
print("Received:", stock)
stock -= sold
print("Stock:", stock)
print(stock // capacity, stock % capacity)
print("Check:", stock + sold - received)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

</div>
