<div dir="rtl">

# תרגיל 36: עלות מדורגת: חניון

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו כמות שימוש שלמה לא שלילית.

- עבור 8 יחידות ראשונות המחיר 5 ליחידה, עבור 10 היחידות הבאות 6 ליחידה, וכל יחידה מעבר ל-18 עולה 11.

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
8
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 40
Units: 8
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
18
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 100
Units: 18
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
21
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Cost: 133
Units: 21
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
if qty <= 8:
    cost = qty * 5
elif qty <= 18:
    cost = 8 * 5 + (qty - 8) * 6
else:
    cost = 8 * 5 + 10 * 6 + (qty - 18) * 11
print("Cost:", cost)
print("Units:", qty)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

</div>
