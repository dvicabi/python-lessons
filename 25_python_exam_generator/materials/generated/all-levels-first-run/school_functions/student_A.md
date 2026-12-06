<div dir="rtl">

# תיכון · פעולות ורקורסיה · מבחן תרגול

גרסה A · 90 דקות · 100 נקודות

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
אין להשתמש בכלים הבאים: break, continue, טאפלים ופירוק ערכים, מילונים, קבוצות, בניית אוספים מקוצרת, פונקציות lambda, global, nonlocal, ייבוא ספריות, with, דקורטורים, פרמטרים מתקדמים (*args, **kwargs).
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: בדיקת סימטריה באמצעות גבולות (31 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו is_mirror(text, left, right) הבודקת רקורסיבית אם המקטע הסגור [left,right] סימטרי. כאשר left>=right התוצאה True. אין ליצור חיתוכים, ואין להשתמש בלולאות. הנתונים הם text='abcda'; בדקו את כל המחרוזת ושמרו והדפיסו result. הטקסט מורכב מתווים פשוטים, והבדיקה רגישה לאותיות.


## שאלה 2: שינוי אובייקט לעומת קישור מקומי (21 נקודות)

הסבירו מדוע append משנה את original אצל הקורא, אך ההשמה values = [0] אינה מחליפה אותה. ציינו את תוכן original ואת returned בסיום, והאם הן אותו אובייקט. יש להבחין בין שינוי רשימה לבין קישור שם מקומי.

```python
def revise(values):
    values.append(10)
    values = [0]
    return values

original = [6]
returned = revise(original)
print(original)
print(returned)
```


## שאלה 3: מסלולים בצעדים של שתיים ושלוש (28 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
def count_routes(distance):
    if distance == 0:
        return 1
    if distance < 0:
        return 0
    return count_routes(distance - 2) + count_routes(distance - 3)

result = count_routes(6)
print(result)
```


## שאלה 4: כמות מאושרת במסגרת יתרה (20 נקודות)

בתוכנית שלפניכם יש תקלה. מצאו אותה, הסבירו כיצד היא משפיעה ותקנו את הקוד כך שיקיים את הדרישות.

כתבו approved_amount(requested, remaining) שמחזירה את הכמות המרבית שאפשר לאשר מתוך הבקשה בלי לעבור את היתרה. אם אחד הפרמטרים שלילי, החזירו 0. אין להדפיס מתוך הפונקציה. לאחר ההגדרה שמרו ב־result את הקריאה עם 12, 15 והדפיסו result.

```python
def approved_amount(requested, remaining):
    if requested < 0 or remaining < 0:
        return 0
    if requested <= remaining:
        return requested
    return requested

result = approved_amount(12, 15)
print(result)
```


</div>
