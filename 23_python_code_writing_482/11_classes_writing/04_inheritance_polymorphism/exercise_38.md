<div dir="rtl">

# תרגיל 38: הרחבת מתודה עם super ב

**נושא:** ירושה ופולימורפיזם

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Report` עם `points` ומתודה `score` המחזירה `points` כפול 2.

- מחלקה `BonusReport` יורשת, מוסיפה `bonus` בבנאי בעזרת `super`, ודורסת `score` כך שתוסיף `bonus` לתוצאת `super()`.`score()`.

- צרו `Report(6)` ו-`BonusReport(12,5)`, הדפיסו ניקוד, שנו `points` של השני ל-6, והדפיסו שוב.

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
12 29
12 17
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
class Report:
    def __init__(self, points):
        self.points = points

    def score(self):
        return self.points * 2

class BonusReport(Report):
    def __init__(self, points, bonus):
        super().__init__(points)
        self.bonus = bonus

    def score(self):
        return super().score() + self.bonus

first = Report(6)
second = BonusReport(12, 5)
print(first.score(), second.score())
second.points = 6
print(first.score(), second.score())
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

</div>
