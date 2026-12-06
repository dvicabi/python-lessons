<div dir="rtl">

# תיכון · מחלקות וירושה · מבחן תרגול

גרסה A · 90 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
אין להשתמש בכלים הבאים: break, continue, טאפלים ופירוק ערכים, מילונים, קבוצות, בניית אוספים מקוצרת, פונקציות lambda, global, nonlocal, ייבוא ספריות, with, דקורטורים, פרמטרים מתקדמים (*args, **kwargs).
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: רצף התראות ממושך (31 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו longest_alert(readings, threshold) המחזירה את אורך הרצף הרציף הארוך ביותר של ערכים שלפחות threshold. רשימה ריקה מחזירה 0. אין לשנות את הרשימה או להשתמש ב־max. חשבו result עבור readings=[7, 10, 7, 10, 12, 12, 7, 11], threshold=9, והדפיסו אותו.

### פתרון והסבר

3


```python
def longest_alert(readings, threshold):
    longest = 0
    current = 0
    for value in readings:
        if value >= threshold:
            current = current + 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest

readings = [7, 10, 7, 10, 12, 12, 7, 11]
result = longest_alert(readings, 9)
print(result)
```

current מתאר רק את הרצף שמסתיים במיקום הנוכחי. longest שומר את השיא בכל הקידומת שכבר נסרקה.

### רמזים מדורגים

- נדרשים שני מונים בעלי תפקידים שונים.
- ערך נמוך מהסף מאפס רק את הרצף הנוכחי.
- עדכנו את השיא בזמן הארכת רצף.

### טעויות נפוצות

- עדכון השיא רק לאחר סיום רצף מפספס רצף שמגיע לסוף.
- ספירת כל הערכים המתאימים בלי דרישת רציפות.

### דרך חלופית

- אפשר לשמור את אינדקס הערך האחרון שהיה מתחת לסף. לכל ערך מתאים, ההפרש בין האינדקס הנוכחי לבין אותו אינדקס נותן את אורך הרצף הנוכחי, וממנו מעדכנים שיא.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 6 |
| פתרון נכון ונימוק השיטה | 16 |
| טיפול במקרי קצה ובדיקות | 6 |
| בהירות ושמות משתנים | 3 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 3
assert readings == [7, 10, 7, 10, 12, 12, 7, 11]
```

edge_cases

```python
assert longest_alert([], 4) == 0
assert longest_alert([4, 4, 4], 4) == 3
assert longest_alert([2, 3], 4) == 0
assert longest_alert([4, 1, 4, 4], 4) == 2
```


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

### פתרון והסבר

```text
38
```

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

המחלקה הנגזרת משתמשת בחישוב המחיר של האב ומוסיפה שינוי מוגדר. super מפנה למימוש הבא בשרשרת הירושה בלי לשכפל את הנוסחה.

### רמזים מדורגים

- אתחלו את חלק האב בעזרת super.
- שמרו רק את ההנחה בחלק הנגזר.
- ההנחה קבועה להזמנה, לא לכל יחידה.

### טעויות נפוצות

- קריאה ל־self.price מתוך price יוצרת רקורסיה.
- הפחתת ההנחה לפני הכפלה הופכת אותה להנחה לכל יחידה.

### דרך חלופית

- אפשר לממש את כלל ההנחה בהרכבה של עצם ProcessingPlan בתוך עצם אחר. כך מפרידים אחריות בלי ירושה, אך זו חלופה תכנונית ואינה ממלאת את דרישת הירושה בשאלה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 11 |
| מעקב נכון אחר מצב המשתנים | 8 |
| הסבר זרימת הבקרה | 6 |
| דיוק ברווחים ובסוגי הערכים | 3 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 38
```

polymorphism

```python
assert ProcessingPlan(10).price(3) == 30
assert DiscountPlan(10, 4).price(3) == 26
assert DiscountPlan(10, 0).price(2) == 20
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

### פתרון והסבר

```text
14
```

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

העצם מחזיק את הגבולות, והמתודה מחשבת תוצאה בהתאם להם. אין צורך לעדכן שום תכונה בעת הבדיקה.

### רמזים מדורגים

- שמרו את הגבולות בבנאי.
- טפלו בשני צדי התחום בנפרד.
- שוויון לגבול הוא ערך תקף בתוך התחום.

### טעויות נפוצות

- שינוי low או high כדי להתאים לערך.
- שימוש בשם low בלי self בתוך מתודה.

### דרך חלופית

- אפשר לאתחל result=value, לעדכן אותו ל־low או ל־high לפי הצורך, ולהחזיר פעם אחת בסוף. אין צורך לשנות שום תכונה של העצם.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 10 |
| מעקב נכון אחר מצב המשתנים | 8 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 14
assert allowed.low == 14
assert allowed.high == 22
```

boundaries

```python
r = AllowedRange(2, 5)
assert r.clamp(2) == 2
assert r.clamp(5) == 5
assert r.clamp(3) == 3
assert r.clamp(9) == 5
assert AllowedRange(4, 4).clamp(0) == 4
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

### פתרון והסבר

5
None

תשובה נכונה: 3

```python
def announce(number):
    print(number + 3)

result = announce(2)
print(result)
```

announce מדפיסה את הסכום, אך אין בה return עם ערך. לכן הקריאה מחזירה None, שנשמר ב־result ומודפס בשורה השנייה.

### רמזים מדורגים

- עקבו בנפרד אחרי מה שמופיע על המסך ואחרי מה שחוזר לקורא.
- האם יש return בגוף הפונקציה?
- print עצמה אינה קובעת את ערך החזרה של announce.

### טעויות נפוצות

- הנחה שמה שהודפס הוא בהכרח ערך החזרה.
- התעלמות מהדפסה שמתרחשת בתוך הפונקציה.

### דרך חלופית

- אפשר לבנות שני טורים נפרדים: טור 'פלט למסך' וטור 'ערך מוחזר'. מילוי הטורים לכל קריאה מונע את הערבוב בין print לבין return.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| בחירת התשובה הנכונה | 6 |
| הנמקה התואמת את התנהגות הקוד | 8 |
| בהירות ההסבר | 2 |

### בדיקות פתרון

מצב: passed

return_value

```python
assert result is None
```


## הערות בקרת איכות

- דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

</div>
