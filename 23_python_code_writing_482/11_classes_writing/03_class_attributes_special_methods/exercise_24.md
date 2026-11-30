<div dir="rtl">

# תרגיל 24: classmethod להגדרת תעריף ב

**נושא:** מאפייני מחלקה ומתודות מיוחדות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Service` עם `rate`=5 כמאפיין מחלקה.

- הבנאי מקבל `units`; המתודה `cost` מחזירה `units` כפול `rate`.

- המתודה `set_rate` היא `classmethod` המחליפה `rate` ל-`new_rate`.

- צרו שני שירותים עם 6,12; הדפיסו עלויות לפני ואחרי שינוי `rate` ל-7.

## הגבלות

מאפייני מחלקה, `classmethod`, `property` ומתודות מיוחדות.

רק לאחר שנלמדו.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
30 60
42 84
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
class Service:
    rate = 5

    def __init__(self, units):
        self.units = units

    def cost(self):
        return self.units * self.rate

    @classmethod
    def set_rate(cls, new_rate):
        cls.rate = new_rate

first = Service(6)
second = Service(12)
print(first.cost(), second.cost())
Service.set_rate(7)
print(first.cost(), second.cost())
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

</div>
