<div dir="rtl">

# תרגיל 29: מתודה מיוחדת להשוואה א

**נושא:** מאפייני מחלקה ומתודות מיוחדות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Score` עם `points`.

- הגדירו `__lt__(self,other)` המחזירה `True` כאשר `points` של `self` קטן משל `other`.

- צרו שלושה אובייקטים 4,9,4.

- הדפיסו `a`&lt;`b`, `b`&lt;`a`, `a`&lt;`c` והשוו גם שינוי `points` של `c` ל-7.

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

a = Score(4)
b = Score(9)
c = Score(4)
print(a < b, b < a, a < c)
c.points = 7
print(a < c)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
