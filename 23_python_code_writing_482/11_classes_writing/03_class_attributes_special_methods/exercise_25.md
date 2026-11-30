<div dir="rtl">

# תרגיל 25: property לחישוב ערך נגזר א

**נושא:** מאפייני מחלקה ומתודות מיוחדות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Rectangle` עם `width`,`height`.

- הגדירו `property` בשם `area` המחושב בכל גישה כמכפלת הצלעות.

- צרו מלבן 4 על 9, הדפיסו `area`, שנו `width` ל-7 והדפיסו שוב.

- אין לשמור `area` כמשתנה נפרד.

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
36
63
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
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

rect = Rectangle(4, 9)
print(rect.area)
rect.width = 7
print(rect.area)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

</div>
