<div dir="rtl">

# תרגיל 06: רשימה של אובייקטים ב

**נושא:** מחלקות ואובייקטים

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה `Item`.

- צרו שלושה פריטים בעזרת לולאה עם `amount` מהערכים \[6, 12, 5\].

- צרו רשימת אובייקטים; הדפיסו כל `amount` וסכום כל הכמויות.

## הגבלות

מחלקות, מופעים, מאפיינים ורשימות.

ללא מתודות מיוחדות בשלב זה.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
6
12
5
Total: 23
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
class Item:
    pass

items = []
for value in [6, 12, 5]:
    item = Item()
    item.amount = value
    items.append(item)
total = 0
for item in items:
    print(item.amount)
    total += item.amount
print("Total:", total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

</div>
