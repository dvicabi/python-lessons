<div dir="rtl">

# מבחן ניתוח נתונים בפייתון

גרסה A · 120 דקות · 100 נקודות

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: חלוקה עם מסכה וללא ערכים לא מוגדרים (25 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import numpy as np

counts = np.array([6, 9, 12, 0], dtype=float)
seconds = np.array([2, 0, 4, 0], dtype=float)
rates = np.zeros_like(counts)
np.divide(counts, seconds, out=rates, where=seconds != 0)
print(rates.tolist())
```


## שאלה 2: צירוף עם מוצר ללא קטגוריה (28 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

orders נבנה מהנתונים {'product': ['p1', 'p3', 'p2'], 'units': [8, 5, 7]}; catalog נבנה מ־{'product': ['p1', 'p2'], 'category': ['office', 'lab']}. צרפו קטגוריה לכל הזמנה ב־left merge על product, עם validate='many_to_one' ו־sort=False. החליפו קטגוריה חסרה ב־unknown, שמרו joined, והדפיסו את רשימת category. כל הזמנה חייבת להישמר ובסדר המקורי.


## שאלה 3: ניסוי בינומי שניתן לשחזר (24 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import numpy as np

generator = np.random.default_rng(292)
samples = generator.binomial(1, 0.8, size=240)
repeated = np.random.default_rng(292).binomial(1, 0.8, size=240)
print(samples.size)
print(bool(np.array_equal(samples, repeated)))
```


## שאלה 4: מרכוז לפי עמודה עם שידור (23 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import numpy as np

data = np.array([[5, 7], [9, 11], [13, 15]], dtype=float)
means = data.mean(axis=0)
centered = data - means
print(centered.tolist())
```


</div>
