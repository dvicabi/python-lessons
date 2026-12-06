<div dir="rtl">

# נתונים · NumPy ו-pandas · מבחן תרגול

גרסה A · 120 דקות · 100 נקודות

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: ניסוי בינומי שניתן לשחזר (24 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import numpy as np

generator = np.random.default_rng(172)
samples = generator.binomial(1, 0.8, size=480)
repeated = np.random.default_rng(172).binomial(1, 0.8, size=480)
print(samples.size)
print(bool(np.array_equal(samples, repeated)))
```


## שאלה 2: מרכוז לפי עמודה עם שידור (23 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

צרו data כמערך float מהנתונים [[6, 8], [10, 12], [14, 16]]. חשבו means עבור כל עמודה, ובנו centered = data - means ללא לולאות. אין לשנות data. הדפיסו centered.tolist(). הסבירו מדוע הצורות מתאימות ל־broadcasting.


## שאלה 3: חלוקה עם מסכה וללא ערכים לא מוגדרים (25 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import numpy as np

counts = np.array([8, 9, 16, 0], dtype=float)
seconds = np.array([2, 0, 4, 0], dtype=float)
rates = np.zeros_like(counts)
np.divide(counts, seconds, out=rates, where=seconds != 0)
print(rates.tolist())
```


## שאלה 4: צירוף עם מוצר ללא קטגוריה (28 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import pandas as pd

orders = pd.DataFrame({'product': ['p1', 'p3', 'p2'], 'units': [2, 4, 6]})
catalog = pd.DataFrame({'product': ['p1', 'p2'], 'category': ['office', 'lab']})
joined = orders.merge(catalog, on="product", how="left", sort=False, validate="many_to_one")
joined["category"] = joined["category"].fillna("unknown")
print(joined["category"].tolist())
```


</div>
