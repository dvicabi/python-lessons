<div dir="rtl">

# תרגיל 33: עלות מדורגת: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו כמות שימוש שלמה לא שלילית.

- עבור 10 יחידות ראשונות המחיר 3 ליחידה, עבור 10 היחידות הבאות 5 ליחידה, וכל יחידה מעבר ל-20 עולה 8.

- הדפיסו עלות כוללת וכמות שימוש.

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
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 30
Units: 10
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 80
Units: 20
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
23
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 104
Units: 23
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
qty = int(input())
if qty <= 10:
    cost = qty * 3
elif qty <= 20:
    cost = 10 * 3 + (qty - 10) * 5
else:
    cost = 10 * 3 + 10 * 5 + (qty - 20) * 8
print("Cost:", cost)
print("Units:", qty)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

</div>
