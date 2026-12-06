<div dir="rtl">

# מבחן Python: תכנון, רקורסיה וניהול נתונים

גרסה A · 150 דקות · 100 נקודות

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: בדיקת סימטריה באמצעות גבולות (19 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
def is_mirror(text, left, right):
    if left >= right:
        return True
    if text[left] != text[right]:
        return False
    return is_mirror(text, left + 1, right - 1)

text = 'abcda'
result = is_mirror(text, 0, len(text) - 1)
print(result)
```


## שאלה 2: רצף התראות ממושך (19 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו longest_alert(readings, threshold) המחזירה את אורך הרצף הרציף הארוך ביותר של ערכים שלפחות threshold. רשימה ריקה מחזירה 0. אין לשנות את הרשימה או להשתמש ב־max. חשבו result עבור readings=[8, 7, 12, 8, 7, 11, 7, 7], threshold=9, והדפיסו אותו.


## שאלה 3: תחום מותר כעצם (16 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

ממשו AllowedRange(low, high), כאשר low<=high. המתודה clamp(value) מחזירה low אם הערך קטן מהתחום, high אם הוא גדול ממנו, ואת הערך עצמו אחרת. המתודה אינה משנה את הגבולות. צרו תחום [18,26], חשבו result עבור 16 והדפיסו אותו.


## שאלה 4: המרה עם ברירת מחדל (16 נקודות)

בתוכנית שלפניכם יש תקלה. מצאו אותה, הסבירו כיצד היא משפיעה ותקנו את הקוד כך שיקיים את הדרישות.

כתבו read_nonnegative(text, fallback). text היא מחרוזת. אם int(text) מצליחה והתוצאה אינה שלילית, החזירו אותה; אחרת החזירו fallback, מספר שלם לא שלילי. טפלו ב־ValueError במפורש. הדפיסו result עבור text='3.5', fallback=36.

```python
def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value <= 0:
        return fallback
    return value

result = read_nonnegative('3.5', 36)
print(result)
```


## שאלה 5: סכימת קובץ טקסט בזיכרון (15 נקודות)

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

stream = io.StringIO('4\n\n 11 \n14\n')
result = sum_stream(stream)
print(result)
```


## שאלה 6: איחוד כמויות בלי שינוי המקור (15 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו combine_stock(current, incoming) שמחזירה מילון חדש המכיל את כל המוצרים וסכום הכמויות עבור מוצר המופיע בשני המילונים. אין לשנות אף קלט. כל הכמויות שלמות ולא שליליות. current={'pens': 5, 'pads': 2}, incoming={'pens': 4, 'clips': 8}. שמרו result והדפיסו אותו.


</div>
