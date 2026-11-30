<div dir="rtl">

# תרגיל 14: מכסה ושינוי מצב ב

**נושא:** בנאים ומתודות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Wallet` עם בנאי שמקבל `balance`.

- מתודה `spend(qty)` מחזירה `True` ומפחיתה כמות רק אם `qty` חיובית ולא גדולה מהיתרה; אחרת `False` בלי שינוי.

- צרו ארנק עם 12, נסו לצרוך 5, 12, 7, 0, והדפיסו לכל ניסיון תוצאה ויתרה.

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
True 7
False 7
True 0
False 0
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
class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def spend(self, qty):
        if qty > 0 and qty <= self.balance:
            self.balance -= qty
            return True
        return False

wallet = Wallet(12)
for qty in [5, 12, 7, 0]:
    print(wallet.spend(qty), wallet.balance)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

</div>
