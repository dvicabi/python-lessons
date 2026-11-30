<div dir="rtl">

# תרגיל 21: מאפיין מחלקה לספירת מופעים א

**נושא:** מאפייני מחלקה ומתודות מיוחדות

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Ticket` עם מאפיין מחלקה `total`=0.

- כל יצירת כרטיס מגדילה `total` פעם אחת ושומרת `code` אישי.

- צרו כרטיסים 4,9, הדפיסו `total` והקודים; צרו 3 והדפיסו שוב `total` והקוד.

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
2 4 9
3 3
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
class Ticket:
    total = 0

    def __init__(self, code):
        self.code = code
        Ticket.total += 1

first = Ticket(4)
second = Ticket(9)
print(Ticket.total, first.code, second.code)
third = Ticket(3)
print(Ticket.total, third.code)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

</div>
