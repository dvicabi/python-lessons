<div dir="rtl">

# תרגיל 05: רשימה של אובייקטים א

**נושא:** מחלקות ואובייקטים

**מקבץ:** בינוני

[התרגיל הקודם](exercise_04.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_06.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה `Item`.

- צרו שלושה פריטים בעזרת לולאה עם `amount` מהערכים \[4, 9, 3\].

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
4
9
3
Total: 16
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
for value in [4, 9, 3]:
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

[התרגיל הקודם](exercise_04.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_06.md)

</div>
