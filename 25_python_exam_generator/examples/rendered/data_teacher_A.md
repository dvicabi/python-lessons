<div dir="rtl">

# מבחן ניתוח נתונים בפייתון

גרסה A · 120 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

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

### פתרון והסבר

[3.0, 0.0, 3.0, 0.0]


```python
import numpy as np

counts = np.array([6, 9, 12, 0], dtype=float)
seconds = np.array([2, 0, 4, 0], dtype=float)
rates = np.zeros_like(counts)
np.divide(counts, seconds, out=rates, where=seconds != 0)
print(rates.tolist())
```

where מונעת ביצוע חלוקה במיקומים המסומנים False. out מאותחל לאפס מבטיח שערכים שנדילגו יהיו מוגדרים.

### רמזים מדורגים

- מסכת ההיתר תלויה במכנה.
- where אינה קובעת לבדה את ערכי המיקומים שנדילגו.
- הכינו מראש מערך out מלא באפסים.

### טעויות נפוצות

- out לא מאותחל עלול להשאיר זיכרון לא מוגדר במיקומים שנדילגו.
- חלוקה לפני המסכה עדיין מחלקת באפס.

### דרך חלופית

- להשוואה בלבד, אפשר לאתחל rates לאפס ואז להציב רק באינדקסי המסכה: rates[mask]=counts[mask]/seconds[mask]. החלוקה מתבצעת רק על מכנים תקינים, אך דרך זו אינה ממלאת את הדרישה לתרגל np.divide עם out ו־where.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 10 |
| מעקב נכון אחר מצב המשתנים | 8 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

safe_rates

```python
assert rates.tolist() == [3.0, 0.0, 3.0, 0.0]
assert bool(np.all(np.isfinite(rates)))
assert rates[1] == 0
assert rates[3] == 0
```


## שאלה 2: צירוף עם מוצר ללא קטגוריה (28 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

orders נבנה מהנתונים {'product': ['p1', 'p3', 'p2'], 'units': [8, 5, 7]}; catalog נבנה מ־{'product': ['p1', 'p2'], 'category': ['office', 'lab']}. צרפו קטגוריה לכל הזמנה ב־left merge על product, עם validate='many_to_one' ו־sort=False. החליפו קטגוריה חסרה ב־unknown, שמרו joined, והדפיסו את רשימת category. כל הזמנה חייבת להישמר ובסדר המקורי.

### פתרון והסבר

['office', 'unknown', 'lab']


```python
import pandas as pd

orders = pd.DataFrame({'product': ['p1', 'p3', 'p2'], 'units': [8, 5, 7]})
catalog = pd.DataFrame({'product': ['p1', 'p2'], 'category': ['office', 'lab']})
joined = orders.merge(catalog, on="product", how="left", sort=False, validate="many_to_one")
joined["category"] = joined["category"].fillna("unknown")
print(joined["category"].tolist())
```

left join שומר את רשומות ההזמנות, גם בלי התאמה בקטלוג. validate בודקת שלכל מוצר יש לכל היותר שורת קטלוג אחת, כדי למנוע הכפלת הזמנות.

### רמזים מדורגים

- איזו טבלה מגדירה את הרשומות שאסור לאבד?
- החלפת החסר נעשית אחרי הצירוף.
- יחס many_to_one הוא חלק מחוזה הנתונים.

### טעויות נפוצות

- inner join משמיט את p3.
- קטלוג עם כפילות מפתח יכול להכפיל שורות ללא validate.

### דרך חלופית

- להשוואה בלבד, כאשר מפתח הקטלוג ייחודי, אפשר לבנות Series ממופתח לפי product ולהשתמש ב־orders['product'].map. יש לאמת ייחודיות ולטפל בחסרים; זו חלופה רעיונית שאינה ממלאת את דרישת השאלה להשתמש ב־merge עם validate.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 6 |
| פתרון נכון ונימוק השיטה | 14 |
| טיפול במקרי קצה ובדיקות | 5 |
| בהירות ושמות משתנים | 3 |

### בדיקות פתרון

מצב: passed

left_join

```python
assert joined['category'].tolist() == ['office', 'unknown', 'lab']
assert joined['product'].tolist() == ['p1', 'p3', 'p2']
assert joined['units'].tolist() == [8, 5, 7]
assert len(joined) == len(orders)
```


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

### פתרון והסבר

240
True


```python
import numpy as np

generator = np.random.default_rng(292)
samples = generator.binomial(1, 0.8, size=240)
repeated = np.random.default_rng(292).binomial(1, 0.8, size=240)
print(samples.size)
print(bool(np.array_equal(samples, repeated)))
```

שני מחוללים נפרדים עם אותו seed ואותה סדרת קריאות מאפשרים שחזור בסביבה ובגרסת ספרייה קבועות. זה אינו מבטיח התפלגות מדגמית מדויקת או זהות בין כל גרסאות הספרייה.

### רמזים מדורגים

- השתמשו במופע Generator ולא בפונקציות גלובליות.
- המחולל השני צריך להתחיל מחדש מאותו seed.
- בדקו תכונות דטרמיניסטיות בלי לדרוש תוצאה סטטיסטית מדויקת.

### טעויות נפוצות

- שתי קריאות עוקבות לאותו מחולל אינן מתחילות מאותו מצב.
- מבחן שדורש mean()==p עלול להיכשל באופן טבעי.

### דרך חלופית

- להשוואה בלבד, אפשר לשחזר באמצעות שמירת מצב ה־bit_generator והחזרתו לפני הקריאה החוזרת. זה שימושי לשחזור קטע בניסוי ארוך, אך אינו ממלא את הדרישה ליצור Generator חדש עם אותו seed, ומחייב ניהול מדויק של המצב וגרסת הסביבה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 10 |
| מעקב נכון אחר מצב המשתנים | 7 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

reproducibility

```python
assert samples.shape == (240,)
assert bool(np.array_equal(samples, repeated))
assert bool(np.all((samples == 0) | (samples == 1)))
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

### פתרון והסבר

[[-4.0, -4.0], [0.0, 0.0], [4.0, 4.0]]


```python
import numpy as np

data = np.array([[5, 7], [9, 11], [13, 15]], dtype=float)
means = data.mean(axis=0)
centered = data - means
print(centered.tolist())
```

data בצורה (3,2), ו־means בצורה (2,). NumPy מתאים את הממד האחרון ומשדר את שני הממוצעים לכל שורה.

### רמזים מדורגים

- ממוצע נדרש לכל עמודה ולא לכל המערך.
- רשמו את shape של כל צד.
- חיסור רגיל יוצר תוצאה חדשה; -= היה משנה את המקור.

### טעויות נפוצות

- mean ללא axis יוצר ממוצע כולל.
- הנחה ש־broadcasting מחייב להעתיק ידנית את שורת הממוצעים.

### דרך חלופית

- אפשר להשתמש ב־mean(axis=0, keepdims=True), כך שהממוצעים יהיו בצורה (1,columns). השידור לאותן שורות נשאר תקין, והצורה המפורשת מקלה להסביר את התאמת הממדים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 9 |
| מעקב נכון אחר מצב המשתנים | 7 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

centered

```python
assert centered.tolist() == [[-4.0, -4.0], [0.0, 0.0], [4.0, 4.0]]
assert data.tolist() == [[5.0, 7.0], [9.0, 11.0], [13.0, 15.0]]
assert np.allclose(centered.mean(axis=0), [0, 0])
```


## הערות בקרת איכות

- דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

</div>
