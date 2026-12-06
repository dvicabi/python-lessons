<div dir="rtl">

# מבחן Python: תכנון, רקורסיה וניהול נתונים

גרסה B · 150 דקות · 100 נקודות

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

text = 'radarx'
result = is_mirror(text, 0, len(text) - 1)
print(result)
```


## שאלה 2: רצף התראות ממושך (19 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו longest_alert(readings, threshold) המחזירה את אורך הרצף הרציף הארוך ביותר של ערכים שלפחות threshold. רשימה ריקה מחזירה 0. אין לשנות את הרשימה או להשתמש ב־max. חשבו result עבור readings=[9, 4, 6, 4, 5, 6, 5, 4], threshold=6, והדפיסו אותו.


## שאלה 3: תחום מותר כעצם (16 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

ממשו AllowedRange(low, high), כאשר low<=high. המתודה clamp(value) מחזירה low אם הערך קטן מהתחום, high אם הוא גדול ממנו, ואת הערך עצמו אחרת. המתודה אינה משנה את הגבולות. צרו תחום [16,25], חשבו result עבור 14 והדפיסו אותו.


## שאלה 4: המרה עם ברירת מחדל (16 נקודות)

בתוכנית שלפניכם יש תקלה. מצאו אותה, הסבירו כיצד היא משפיעה ותקנו את הקוד כך שיקיים את הדרישות.

כתבו read_nonnegative(text, fallback). text היא מחרוזת. אם int(text) מצליחה והתוצאה אינה שלילית, החזירו אותה; אחרת החזירו fallback, מספר שלם לא שלילי. טפלו ב־ValueError במפורש. הדפיסו result עבור text='0', fallback=34.

```python
def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value <= 0:
        return fallback
    return value

result = read_nonnegative('0', 34)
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

stream = io.StringIO('17\n\n 10 \n9\n')
result = sum_stream(stream)
print(result)
```


## שאלה 6: איחוד כמויות בלי שינוי המקור (15 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו combine_stock(current, incoming) שמחזירה מילון חדש המכיל את כל המוצרים וסכום הכמויות עבור מוצר המופיע בשני המילונים. אין לשנות אף קלט. כל הכמויות שלמות ולא שליליות. current={'pens': 7, 'pads': 3}, incoming={'pens': 5, 'clips': 9}. שמרו result והדפיסו אותו.


</div>
