<div dir="rtl">

# אקדמיה · Python ליבה · מבחן תרגול

גרסה A · 120 דקות · 100 נקודות

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: תחום מותר כעצם (17 נקודות)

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

allowed = AllowedRange(14, 23)
result = allowed.clamp(12)
print(result)
```


## שאלה 2: בדיקת סימטריה באמצעות גבולות (21 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו is_mirror(text, left, right) הבודקת רקורסיבית אם המקטע הסגור [left,right] סימטרי. כאשר left>=right התוצאה True. אין ליצור חיתוכים, ואין להשתמש בלולאות. הנתונים הם text='abcda'; בדקו את כל המחרוזת ושמרו והדפיסו result. הטקסט מורכב מתווים פשוטים, והבדיקה רגישה לאותיות.


## שאלה 3: איחוד כמויות בלי שינוי המקור (17 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
def combine_stock(current, incoming):
    result = current.copy()
    for product in incoming:
        if product in result:
            result[product] = result[product] + incoming[product]
        else:
            result[product] = incoming[product]
    return result

current = {'pens': 6, 'pads': 4}
incoming = {'pens': 2, 'clips': 6}
result = combine_stock(current, incoming)
print(result)
```


## שאלה 4: המרה עם ברירת מחדל (17 נקודות)

בתוכנית שלפניכם יש תקלה. מצאו אותה, הסבירו כיצד היא משפיעה ותקנו את הקוד כך שיקיים את הדרישות.

כתבו read_nonnegative(text, fallback). text היא מחרוזת. אם int(text) מצליחה והתוצאה אינה שלילית, החזירו אותה; אחרת החזירו fallback, מספר שלם לא שלילי. טפלו ב־ValueError במפורש. הדפיסו result עבור text='3.5', fallback=22.

```python
def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value <= 0:
        return fallback
    return value

result = read_nonnegative('3.5', 22)
print(result)
```


## שאלה 5: הדפסה לעומת ערך מוחזר (11 נקודות)

מהו הפלט המלא של התוכנית? בחרו תשובה אחת והסבירו מהו הערך של result.

```python
def announce(number):
    print(number + 3)

result = announce(3)
print(result)
```

1. 6
6
2. 6
None
3. 6
4. None
6


## שאלה 6: סכימת קובץ טקסט בזיכרון (17 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import io

def sum_stream(stream):
    total = 0
    for line in stream:
        cleaned = line.strip()
        if cleaned != "":
            total = total + int(cleaned)
    return total

stream = io.StringIO('2\n\n 6 \n9\n')
result = sum_stream(stream)
print(result)
```


</div>
