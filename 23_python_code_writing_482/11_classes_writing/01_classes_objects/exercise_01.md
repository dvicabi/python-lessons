<div dir="rtl">

# תרגיל 01: יצירת אובייקטים נפרדים א

**נושא:** מחלקות ואובייקטים

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה בשם `Product`.

- צרו שני אובייקטים `a`,`b`.

- הוסיפו לכל אחד `name` ו-`stock`: הראשון `A` עם 4, השני `B` עם 9.

- שנו רק את המלאי של `a` בתוספת 3.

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
A 4 B 9
A 7 B 9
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
a.stock = 4
b.name = "B"
b.stock = 9
print(a.name, a.stock, b.name, b.stock)
a.stock += 3
print(a.name, a.stock, b.name, b.stock)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

</div>
