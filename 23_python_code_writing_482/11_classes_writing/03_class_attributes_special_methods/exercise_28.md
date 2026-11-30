<div dir="rtl">

# תרגיל 28: מתודות \_\_str\_\_ ו-\_\_len\_\_ ב

**נושא:** מאפייני מחלקה ומתודות מיוחדות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `QueueBox` עם רשימת `items` עצמאית בבנאי.

- מתודה `add` מוסיפה ערך. `__len__` מחזירה מספר פריטים, `__str__` מחזירה "`Queue`: " ואחריו מספר הפריטים כמחרוזת.

- צרו אובייקט, הוסיפו 6,12, הדפיסו אותו ואת `len`, הוסיפו 5 והדפיסו שוב.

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
Queue: 2 2
Queue: 3 3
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
class QueueBox:
    def __init__(self):
        self.items = []

    def add(self, value):
        self.items.append(value)

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return "Queue: " + str(len(self.items))

queue = QueueBox()
queue.add(6)
queue.add(12)
print(queue, len(queue))
queue.add(5)
print(queue, len(queue))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

</div>
