<div dir="rtl">

# נתונים · המחשה ופרשנות · מבחן תרגול

גרסה A · 120 דקות · 100 נקודות

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: שני תרשימים עם סולם משותף (26 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

צרו fig, axes באמצעות plt.subplots(1,2,sharey=True). בצד הראשון בנו תרשים עמודות של before=[8, 10, 10], ובשני after=[6, 8, 8], במיקומים [0,1,2]. כותרות: Before ו־After. אין לפתוח חלון או לכתוב קובץ. הדפיסו את מספר העמודות בכל צד. הסבירו מדוע סולם y משותף נחוץ להשוואה חזותית הוגנת.


## שאלה 2: מפת חום עם ערכים מפורשים (25 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

counts = np.array([[2, 9, 0], [3, 3, 4]])
fig, ax = plt.subplots()
sns.heatmap(counts, annot=True, fmt="d", cbar=False, ax=ax)
ax.set_xlabel("Slot")
ax.set_ylabel("Team")
print(len(ax.texts))
```


## שאלה 3: גרף עם צירים ונתונים נבדקים (21 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import matplotlib.pyplot as plt

days = [1, 2, 3, 4]
counts = [5, 4, 7, 5]
fig, ax = plt.subplots()
ax.plot(days, counts, marker="o")
ax.set_xlabel("Day")
ax.set_ylabel("Count")
ax.set_title("Daily observations")
print(len(ax.lines), ax.get_xlabel())
```


## שאלה 4: צירוף עם מוצר ללא קטגוריה (28 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
import pandas as pd

orders = pd.DataFrame({'product': ['p1', 'p3', 'p2'], 'units': [1, 2, 8]})
catalog = pd.DataFrame({'product': ['p1', 'p2'], 'category': ['office', 'lab']})
joined = orders.merge(catalog, on="product", how="left", sort=False, validate="many_to_one")
joined["category"] = joined["category"].fillna("unknown")
print(joined["category"].tolist())
```


</div>
