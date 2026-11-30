<div dir="rtl">

# תרגיל 40: מערכת רכיבים עם ירושה ב

**נושא:** ירושה ופולימורפיזם

**מקבץ:** אתגר

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Account` עם `balance` ומתודה `charge(amount)` המחזירה `True` ומפחיתה רק סכום חיובי שיש לו כיסוי.

- מחלקה `FeeAccount` דורשת עמלה קבועה 5 לכל חיוב חיובי, וקוראת למתודת הבסיס עם `amount`+עמלה.

- כתבו `Manager` שמקבל רשימת חשבונות ומתודה `process(index,amount)` הבודקת אינדקס חוקי וקוראת ל-`charge`.

- צרו רגיל עם 12 וחשבון עמלה עם 12, בצעו חיובים \[0,6\], \[1,6\], \[1,12\], \[2,1\], \[1,0\].

- הדפיסו תוצאה ויתרות אחרי כל בקשה.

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
True 6 12
True 6 1
False 6 1
False 6 1
False 6 1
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
class Account:
    def __init__(self, balance):
        self.balance = balance

    def charge(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return True
        return False

class FeeAccount(Account):
    def charge(self, amount):
        if amount <= 0:
            return False
        return super().charge(amount + 5)

class Manager:
    def __init__(self, accounts):
        self.accounts = accounts

    def process(self, index, amount):
        if index < 0 or index >= len(self.accounts):
            return False
        return self.accounts[index].charge(amount)

a = Account(12)
b = FeeAccount(12)
manager = Manager([a, b])
for row in [[0, 6], [1, 6], [1, 12], [2, 1], [1, 0]]:
    print(manager.process(row[0], row[1]), a.balance, b.balance)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

</div>
