<div dir="rtl">

# נתונים · המחשה ופרשנות · מבחן תרגול

גרסה A · 120 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: שני תרשימים עם סולם משותף (26 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

צרו fig, axes באמצעות plt.subplots(1,2,sharey=True). בצד הראשון בנו תרשים עמודות של before=[8, 10, 10], ובשני after=[6, 8, 8], במיקומים [0,1,2]. כותרות: Before ו־After. אין לפתוח חלון או לכתוב קובץ. הדפיסו את מספר העמודות בכל צד. הסבירו מדוע סולם y משותף נחוץ להשוואה חזותית הוגנת.

### פתרון והסבר

3 3


```python
import matplotlib.pyplot as plt

before = [8, 10, 10]
after = [6, 8, 8]
fig, axes = plt.subplots(1, 2, sharey=True)
axes[0].bar([0, 1, 2], before)
axes[1].bar([0, 1, 2], after)
axes[0].set_title("Before")
axes[1].set_title("After")
print(len(axes[0].patches), len(axes[1].patches))
```

sharey=True מקשר את גבולות ציר y. ללא סולם משותף, עמודות בגבהים חזותיים דומים עלולות לייצג כמויות שונות.

### רמזים מדורגים

- כל צד הוא Axes נפרד.
- בחרו שיתוף y בעת יצירת הצירים.
- בדקו גם את גובה כל עמודה באובייקט התרשים.

### טעויות נפוצות

- אותו figsize אינו מבטיח סולם ערכים משותף.
- ציור שתי הסדרות באותו ax אינו יוצר שני לוחות.

### דרך חלופית

- להשוואה בלבד, אפשר לחשב גבול y עליון משותף ולהחיל ax.set_ylim על שני הלוחות. התוצאה החזותית יכולה להיות זהה, אך דרך זו אינה ממלאת את הדרישה ל־sharey=True, ויש לעדכן את שני הטווחים בכל שינוי.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 5 |
| פתרון נכון ונימוק השיטה | 13 |
| טיפול במקרי קצה ובדיקות | 5 |
| בהירות ושמות משתנים | 3 |

### בדיקות פתרון

מצב: passed

panels

```python
assert [bar.get_height() for bar in axes[0].patches] == [8, 10, 10]
assert [bar.get_height() for bar in axes[1].patches] == [6, 8, 8]
assert axes[0].get_shared_y_axes().joined(axes[0], axes[1])
plt.close(fig)
```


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

### פתרון והסבר

```text
6
```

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

annot מוסיפה את הערך של כל תא, כך שהקורא אינו תלוי רק בצבע. fmt='d' מתאים לנתונים שלמים. בשאלה הוגדר להסיר את סרגל הצבע ולהציג את המספרים במפורש.

### רמזים מדורגים

- העבירו ax כדי לקבוע היכן יופיע הגרף.
- בחרו פורמט שמתאים לסוג הנתונים.
- מספר התוויות צריך להיות מספר התאים.

### טעויות נפוצות

- fmt='d' עם נתוני float אינו מתאים ללא המרה.
- אובדן משמעות הצירים כאשר אין תוויות.

### דרך חלופית

- להשוואה בלבד, אפשר ליצור מפה עם Matplotlib imshow ולהוסיף טקסט לכל תא בלולאות. הדבר נותן שליטה מלאה אך דורש יותר קוד, ואינו ממלא את דרישת השאלה להשתמש ב־sns.heatmap.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 10 |
| מעקב נכון אחר מצב המשתנים | 8 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

heatmap

```python
assert len(ax.texts) == 6
assert [label.get_text() for label in ax.texts] == ['2', '9', '0', '3', '3', '4']
assert ax.get_xlabel() == 'Slot'
assert ax.get_ylabel() == 'Team'
plt.close(fig)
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

### פתרון והסבר

```text
1 Day
```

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

ממשק העצמים של Matplotlib קושר את כל השינויים ל־ax מוגדר. התוויות הן חלק מקריאות הגרף, ובדיקת נתוני Line2D משלימה בדיקה חזותית.

### רמזים מדורגים

- plt.subplots מחזירה Figure ו־Axes.
- הפעילו את פעולות הגרף על ax.
- אובייקט הקו שומר את נתוני x ו־y.

### טעויות נפוצות

- היפוך x ו־y משנה את משמעות הגרף.
- גרף תקין טכנית עם תוויות חסרות עדיין אינו מסביר את הנתונים.

### דרך חלופית

- אפשר לקבוע xlabel, ylabel ו־title בקריאה אחת ל־ax.set במקום בשלוש מתודות. הנתונים ואובייקט Axes נשארים זהים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 9 |
| מעקב נכון אחר מצב המשתנים | 6 |
| הסבר זרימת הבקרה | 4 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

plot_contract

```python
assert len(ax.lines) == 1
assert ax.lines[0].get_xdata().tolist() == [1, 2, 3, 4]
assert ax.lines[0].get_ydata().tolist() == [5, 4, 7, 5]
assert ax.get_ylabel() == 'Count'
assert ax.get_title() == 'Daily observations'
plt.close(fig)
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

### פתרון והסבר

```text
['office', 'unknown', 'lab']
```

```python
import pandas as pd

orders = pd.DataFrame({'product': ['p1', 'p3', 'p2'], 'units': [1, 2, 8]})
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
| הפלט המדויק וסדר השורות | 11 |
| מעקב נכון אחר מצב המשתנים | 8 |
| הסבר זרימת הבקרה | 6 |
| דיוק ברווחים ובסוגי הערכים | 3 |

### בדיקות פתרון

מצב: passed

left_join

```python
assert joined['category'].tolist() == ['office', 'unknown', 'lab']
assert joined['product'].tolist() == ['p1', 'p3', 'p2']
assert joined['units'].tolist() == [1, 2, 8]
assert len(joined) == len(orders)
```


## הערות בקרת איכות

- דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

</div>
