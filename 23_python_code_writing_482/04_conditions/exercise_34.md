<div dir="rtl">

# תרגיל 34: עלות מדורגת: מעבדה

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו כמות שימוש שלמה לא שלילית.

- עבור 6 יחידות ראשונות המחיר 2 ליחידה, עבור 9 היחידות הבאות 4 ליחידה, וכל יחידה מעבר ל-15 עולה 6.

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
6
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 12
Units: 6
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
15
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 48
Units: 15
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
18
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 66
Units: 18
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
if qty <= 6:
    cost = qty * 2
elif qty <= 15:
    cost = 6 * 2 + (qty - 6) * 4
else:
    cost = 6 * 2 + 9 * 4 + (qty - 15) * 6
print("Cost:", cost)
print("Units:", qty)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

</div>
