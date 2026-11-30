<div dir="rtl">

# תרגיל 34: בנאי של מחלקת בסיס באמצעות super ב

**נושא:** ירושה ופולימורפיזם

**מקבץ:** בינוני

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Product` עם `name`,`price` ומתודה `total(qty)`.

- מחלקה `DiscountProduct` יורשת, מקבלת גם `discount` קבוע ליחידה, קוראת ל-`super` בבנאי ודורסת `total` כך שתשתמש במחיר פחות `discount` (מובטח חיובי).

- צרו מוצר רגיל במחיר 12, מוזל במחיר 12 ובהנחה 5; הדפיסו מחיר 6 יחידות מכל סוג.

## הגבלות

ירושה, `super`, דריסת מתודות ופולימורפיזם.

ללא מילונים, סטים או טאפל.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
72 42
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
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self, qty):
        return self.price * qty

class DiscountProduct(Product):
    def __init__(self, name, price, discount):
        super().__init__(name, price)
        self.discount = discount

    def total(self, qty):
        return (self.price - self.discount) * qty

a = Product("A", 12)
b = DiscountProduct("B", 12, 5)
print(a.total(6), b.total(6))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

</div>
