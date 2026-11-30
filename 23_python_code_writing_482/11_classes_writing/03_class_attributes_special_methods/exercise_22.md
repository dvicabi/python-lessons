<div dir="rtl">

# תרגיל 22: מאפיין מחלקה לספירת מופעים ב

**נושא:** מאפייני מחלקה ומתודות מיוחדות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_21.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_23.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Ticket` עם מאפיין מחלקה `total`=0.

- כל יצירת כרטיס מגדילה `total` פעם אחת ושומרת `code` אישי.

- צרו כרטיסים 6,12, הדפיסו `total` והקודים; צרו 5 והדפיסו שוב `total` והקוד.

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
2 6 12
3 5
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

first = Ticket(6)
second = Ticket(12)
print(Ticket.total, first.code, second.code)
third = Ticket(5)
print(Ticket.total, third.code)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_21.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_23.md)

</div>
