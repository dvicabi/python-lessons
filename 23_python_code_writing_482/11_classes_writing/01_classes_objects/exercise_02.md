<div dir="rtl">

# תרגיל 02: יצירת אובייקטים נפרדים ב

**נושא:** מחלקות ואובייקטים

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה בשם `Product`.

- צרו שני אובייקטים `a`,`b`.

- הוסיפו לכל אחד `name` ו-`stock`: הראשון `A` עם 6, השני `B` עם 12.

- שנו רק את המלאי של `a` בתוספת 5.

- הדפיסו שני אובייקטים לפני ואחרי.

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
A 6 B 12
A 11 B 12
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
class Product:
    pass

a = Product()
b = Product()
a.name = "A"
a.stock = 6
b.name = "B"
b.stock = 12
print(a.name, a.stock, b.name, b.stock)
a.stock += 5
print(a.name, a.stock, b.name, b.stock)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

</div>
