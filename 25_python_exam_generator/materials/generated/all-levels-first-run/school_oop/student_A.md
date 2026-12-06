<div dir="rtl">

# תיכון · מחלקות וירושה · מבחן תרגול

גרסה A · 90 דקות · 100 נקודות

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
אין להשתמש בכלים הבאים: break, continue, טאפלים ופירוק ערכים, מילונים, קבוצות, בניית אוספים מקוצרת, פונקציות lambda, global, nonlocal, ייבוא ספריות, with, דקורטורים, פרמטרים מתקדמים (*args, **kwargs).
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: רצף התראות ממושך (31 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו longest_alert(readings, threshold) המחזירה את אורך הרצף הרציף הארוך ביותר של ערכים שלפחות threshold. רשימה ריקה מחזירה 0. אין לשנות את הרשימה או להשתמש ב־max. חשבו result עבור readings=[7, 10, 7, 10, 12, 12, 7, 11], threshold=9, והדפיסו אותו.


## שאלה 2: הרחבת מחיר באמצעות ירושה (28 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
class ProcessingPlan:
    def __init__(self, unit_price):
        self.unit_price = unit_price

    def price(self, units):
        return self.unit_price * units

class DiscountPlan(ProcessingPlan):
    def __init__(self, unit_price, discount):
        super().__init__(unit_price)
        self.discount = discount

    def price(self, units):
        return super().price(units) - self.discount

plan = DiscountPlan(14, 4)
result = plan.price(3)
print(result)
```


## שאלה 3: תחום מותר כעצם (25 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
class AllowedRange:
    def __init__(self, low, high):
        self.low = low
        self.high = high

    def clamp(self, value):
        if value < self.low:
            return self.low
        if value > self.high:
            return self.high
        return value

allowed = AllowedRange(14, 22)
result = allowed.clamp(12)
print(result)
```


## שאלה 4: הדפסה לעומת ערך מוחזר (16 נקודות)

מהו הפלט המלא של התוכנית? בחרו תשובה אחת והסבירו מהו הערך של result.

```python
def announce(number):
    print(number + 3)

result = announce(2)
print(result)
```

1. None
5
2. 5
5
3. 5
None
4. 5


</div>
