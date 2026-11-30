<div dir="rtl">

# תרגיל 30: מתודה מיוחדת להשוואה ב

**נושא:** מאפייני מחלקה ומתודות מיוחדות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Score` עם `points`.

- הגדירו `__lt__(self,other)` המחזירה `True` כאשר `points` של `self` קטן משל `other`.

- צרו שלושה אובייקטים 6,12,6.

- הדפיסו `a`&lt;`b`, `b`&lt;`a`, `a`&lt;`c` והשוו גם שינוי `points` של `c` ל-11.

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
True False False
True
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
class Score:
    def __init__(self, points):
        self.points = points

    def __lt__(self, other):
        return self.points < other.points

a = Score(6)
b = Score(12)
c = Score(6)
print(a < b, b < a, a < c)
c.points = 11
print(a < c)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md)

</div>
