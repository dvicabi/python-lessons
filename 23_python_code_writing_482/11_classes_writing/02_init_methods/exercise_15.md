<div dir="rtl">

# תרגיל 15: מונה מוגבל א

**נושא:** בנאים ומתודות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_14.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_16.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Counter` עם בנאי `limit` וערך `value`=0.

- מתודה `add(amount)` מאפשרת שינוי רק אם הערך המוצע בטווח 0 עד `limit` כולל.

- מתודה `reset` מאפסת.

- צרו מונה `limit`=9, בצעו `add(4)`, `add(9)`, `add(-3)`, הציגו אחרי כל ניסיון סטטוס וערך, ואז אפסו והציגו.

## הגבלות

`__init__`, `self`, מתודות, שינוי מצב והרכבת אובייקטים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
True 4
False 4
True 1
0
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
class Counter:
    def __init__(self, limit):
        self.limit = limit
        self.value = 0

    def add(self, amount):
        proposed = self.value + amount
        if proposed >= 0 and proposed <= self.limit:
            self.value = proposed
            return True
        return False

    def reset(self):
        self.value = 0

counter = Counter(9)
for amount in [4, 9, -3]:
    print(counter.add(amount), counter.value)
counter.reset()
print(counter.value)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_14.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_16.md)

</div>
