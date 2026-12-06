<div dir="rtl">

# נתונים · NumPy ו-pandas · מבחן עומק

גרסה A · 158 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.

## שאלה 1: שיוך נקודות למרכזים באמצעות broadcasting (17 נקודות)

points הוא מערך מספרי בגודל (n, 2), ו־centers הוא מערך בגודל (m, 2), כאשר m >= 1. כל הערכים סופיים. כל נקודה תשויך למרכז הקרוב ביותר לפי ריבוע המרחק האוקלידי; בשוויון בוחרים את אינדקס המרכז הקטן ביותר.

א. כתבו assign_centers(points, centers) המחזירה (squared_distances, assignment, counts). מטריצת המרחקים בגודל (n,m), assignment בגודל (n,), ו־counts בגודל (m,) גם כשחלק מהמרכזים לא קיבלו נקודות.

ב. השתמשו ב־broadcasting ללא לולאת Python על נקודות או מרכזים. ציינו את צורת כל מערך ביניים ואת הציר שיש לסכום.

ג. תמכו ב־n=0 בלי לשנות את מערכי הקלט.

ד. הסבירו מדוע אין צורך בשורש לשם בחירת המרכז. נתחו את הזיכרון של מטריצת המרחקים עבור קלט גדול.

### פתרון והסבר

ההפרשים הם בגודל (n,m,2). סכימה על ציר הקואורדינטות נותנת (n,m); argmin על ציר המרכזים מחזיר שיוך לכל נקודה.

```python
import numpy as np

def assign_centers(points, centers):
    points = np.asarray(points, dtype=float)
    centers = np.asarray(centers, dtype=float)
    differences = points[:, None, :] - centers[None, :, :]
    squared_distances = np.sum(differences * differences, axis=2)
    assignment = np.argmin(squared_distances, axis=1)
    counts = np.bincount(assignment, minlength=centers.shape[0])
    return squared_distances, assignment, counts
```

הוספת ציר יחיד מאפשרת לכל נקודה להתחסר מכל מרכז בלי שכפול ידני. axis=2 הוא ציר שתי הקואורדינטות, ואילו axis=1 במטריצת המרחקים הוא ציר המרכזים. argmin מחזיר את ההופעה הראשונה בשוויון, בהתאם לחוזה. minlength שומר אפסים גם עבור מרכזים שלא נבחרו. שורש הוא פונקציה עולה על ערכים אי־שליליים ולכן אינו משנה את המינימום. זמן וזיכרון הדומיננטיים הם O(nm); עבור נתונים גדולים אפשר לחשב במנות כדי להקטין זיכרון זמני, אך כאן החוזה עצמו דורש להחזיר את כל המטריצה.

### רמזים מדורגים

- איזה ציר צריך להיות יחיד כדי לשלב n נקודות עם m מרכזים?
- הפרש הקואורדינטות אינו המרחק הסופי; יש לסכום את ריבועיו.
- בדקו מה קורה לאורך counts כאשר המרכז האחרון לא נבחר.

### טעויות נפוצות

- סכימה על axis=1 במערך ההפרשים מערבבת מרכזים במקום קואורדינטות.
- argmin ללא axis מחזיר מינימום יחיד לכל המטריצה.
- ספירת שיוכים בלי minlength מאבדת מרכזים שלא נבחרו.

### דרך חלופית

- אפשר לחשב מרחקים באמצעות זהות אלגברית ומכפלת מטריצות. יש להביא בחשבון שגיאות עיגול וערכים שליליים זעירים; נוסחת ההפרשים ישירה יותר בתרגיל זה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| צורות ו־broadcasting | 5 |
| מרחקים ושיוך בשוויון | 5 |
| ספירה וקלט ריק | 4 |
| נימוק ועלות זיכרון | 3 |

### בדיקות פתרון

מצב: passed

מרחקים, שוויון ומרכז ללא שיוך

```python
points = np.array([[0., 0.], [1., 0.], [4., 0.]])
centers = np.array([[0., 0.], [2., 0.], [10., 0.]])
before = points.copy()
distances, assignment, counts = assign_centers(points, centers)
np.testing.assert_allclose(distances, [[0, 4, 100], [1, 1, 81], [16, 4, 36]])
np.testing.assert_array_equal(assignment, [0, 0, 1])
np.testing.assert_array_equal(counts, [2, 1, 0])
np.testing.assert_array_equal(points, before)
```

אין נקודות

```python
distances, assignment, counts = assign_centers(np.empty((0, 2)), np.array([[1., 2.], [3., 4.]]))
assert distances.shape == (0, 2) and assignment.shape == (0,)
np.testing.assert_array_equal(counts, [0, 0])
```


## שאלה 2: השוואת מדיניות באותם תרחישי ביקוש (17 נקודות)

בסימולציה הוראתית הביקוש היומי מתפלג פואסון עם פרמטר rate. יוצרים trials תרחישים בלתי תלויים, בכל אחד days ימים. מדיניות A משרתת עד 5 פניות ביום. מדיניות B משרתת עד 5 ביום הראשון, ובהמשך עד 7 אם הביקוש ביום הקודם היה לפחות 6, אחרת עד 5. פניות שלא טופלו אינן עוברות ליום הבא.

א. כתבו compare_capacity(seed, trials, days, rate), המחזירה (demand, unmet_a, unmet_b, mean_gain). שתי המדיניות חייבות לקבל בדיוק את אותה מטריצת ביקוש. unmet_a ו־unmet_b הם סך הפניות שלא טופלו בכל תרחיש; mean_gain הוא ממוצע unmet_a - unmet_b.

ב. השתמשו ב־np.random.default_rng ובדגימה אחת של כל המטריצה. trials ו־days חיוביים, rate אי־שלילי.

ג. הסבירו מדוע שימוש בביקוש של היום הנוכחי לבחירת קיבולת B משנה את הבעיה.

ד. הסבירו מה שחזור באמצעות seed כן מבטיח במסגרת אותה סביבת ספריות, ומה אינו אומר על דיוק האומדן.

### פתרון והסבר

מייצרים מטריצת ביקוש אחת, ומזיזים את המידע יום קדימה בעת יצירת capacity_b. כל שורת מטריצה היא תרחיש מלא.

```python
import numpy as np

def compare_capacity(seed, trials, days, rate):
    rng = np.random.default_rng(seed)
    demand = rng.poisson(rate, size=(trials, days))
    capacity_b = np.full(demand.shape, 5)
    capacity_b[:, 1:] = np.where(demand[:, :-1] >= 6, 7, 5)
    unmet_a = np.maximum(demand - 5, 0).sum(axis=1)
    unmet_b = np.maximum(demand - capacity_b, 0).sum(axis=1)
    mean_gain = float((unmet_a - unmet_b).mean())
    return demand, unmet_a, unmet_b, mean_gain
```

שתי המדיניות נבחנות על אותם תנאים, ולכן הפרש בכל שורה הוא השוואה מזווגת. היום הראשון נשאר בקיבולת 5. פרוסת demand[:, :-1] קובעת רק את capacity_b[:, 1:], ולכן לא משתמשים במידע עתידי. maximum מאפס יתרה שלילית ומונע ״פניות שלא טופלו״ שליליות. סכימה על axis=1 נותנת תוצאה לכל תרחיש. seed קבוע מאפשר לחזור על הדגימה באותה סביבת תוכנה; הוא אינו מבטל שונות מדגמית ואינו הופך את הנחות הפואסון למודל מאומת של מציאות כלשהי.

### רמזים מדורגים

- ציירו טבלה קטנה: שורות הן תרחישים ועמודות הן ימים.
- העמודה שקובעת קיבולת למחר נמצאת משמאל לעמודת הביקוש של מחר.
- מחשבים חוסר לכל יום, ואז מסכמים ימים בנפרד לכל תרחיש.

### טעויות נפוצות

- שתי דגימות נפרדות מוסיפות שינוי בתרחישים להשוואת המדיניות.
- קיבולת שמבוססת על ביקוש היום משתמשת במידע שהחוזה אינו נותן.
- סכימה על axis=0 מחזירה תוצאות לפי יום ולא לפי תרחיש.

### דרך חלופית

- אפשר לבצע לולאה על ימים ולחשב את אותה מדיניות; הגרסה הווקטורית מבליטה את ההזזה בזמן ומונעת ערבוב בין תרחישים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| דגימה משותפת ו־Generator | 4 |
| הזזה בזמן וחישוב קיבולת | 5 |
| צירים ותוצאות תרחיש | 4 |
| פרשנות השחזור ובדיקות | 4 |

### בדיקות פתרון

מצב: passed

שחזור והגדרה עצמאית של המדיניות

```python
first = compare_capacity(47, 50, 9, 6.0)
second = compare_capacity(47, 50, 9, 6.0)
for index in range(3):
    np.testing.assert_array_equal(first[index], second[index])
demand, unmet_a, unmet_b, gain = first
expected_a, expected_b = [], []
for row in demand:
    a = 0
    b = 0
    for day in range(len(row)):
        capacity = 7 if day > 0 and row[day - 1] >= 6 else 5
        a += max(int(row[day]) - 5, 0)
        b += max(int(row[day]) - capacity, 0)
    expected_a.append(a)
    expected_b.append(b)
np.testing.assert_array_equal(unmet_a, expected_a)
np.testing.assert_array_equal(unmet_b, expected_b)
assert gain == float(np.mean(np.array(expected_a) - expected_b))
```

יום יחיד וביקוש אפס

```python
_, a, b, gain = compare_capacity(3, 12, 1, 9)
np.testing.assert_array_equal(a, b)
assert gain == 0.0
demand, a, b, gain = compare_capacity(8, 4, 3, 0)
assert np.all(demand == 0) and np.all(a == 0) and np.all(b == 0) and gain == 0.0
```


## שאלה 3: סף רך ששומר סימן ותחום הגדרה (12 נקודות)

נתון מערך x בכל צורה וסף מספרי סופי tau >= 0. מפעילים סף רך: ערך שגודלו אינו עולה על tau הופך ל־0; מכל ערך אחר מפחיתים tau מהערך המוחלט ושומרים את סימנו. ערך שאינו סופי, כולל NaN או אינסוף, יוחזר כ־NaN.

א. כתבו soft_threshold(x, tau) באמצעות פעולות וקטוריות ו־ufunc, ללא לולאה על האיברים. התוצאה מסוג נקודה צפה ובאותה צורה; אין לשנות את x.

ב. הסבירו מה קורה בדיוק ב־tau וב־‎-tau, ובסף 0.

ג. עבור ערך קלט סופי a, הראו שהשינוי המוחלט אינו גדול מ־tau ושלא מתהפך הסימן של ערך שאינו מתאפס.

ד. כתבו בדיקות לשני סימנים, לסף, לערכים לא סופיים ולמערך ריק.

### פתרון והסבר

הטרנספורמציה היא sign(x) כפול maximum(abs(x)-tau, 0), ולאחריה מסכת ערכים סופיים.

```python
import numpy as np

def soft_threshold(x, tau):
    values = np.asarray(x, dtype=float)
    transformed = np.sign(values) * np.maximum(np.abs(values) - tau, 0)
    return np.where(np.isfinite(values), transformed, np.nan)
```

abs מסיר את הסימן לצורך הפחתת הסף; maximum מונע גודל שלילי, ו־sign מחזיר את כיוון הערך. כאשר |a| <= tau התוצאה אפס ולכן השינוי הוא |a|, שאינו גדול מהסף. אחרת השינוי בדיוק tau והתוצאה שומרת סימן. המסכה האחרונה מגדירה במפורש טיפול בערכים לא סופיים; אין לפרש אינסוף כמדידה גדולה אך תקינה. כל הפעולות יוצרות תוצאה חדשה, ולכן מערך הקלט אינו משתנה. בסף 0 כל הערכים הסופיים נשארים ללא שינוי.

### רמזים מדורגים

- הפרידו בין גודל הערך לבין הסימן שלו.
- כיצד מונעים הפיכת גודל קטן מהסף למספר שלילי?
- יש להגדיר בנפרד מדיניות ל־NaN ולאינסוף.

### טעויות נפוצות

- חיסור tau ישירות מערך שלילי מגדיל את גודלו.
- clip סימטרי מגביל ערכים גדולים; הוא אינו סף רך.
- החלפת מדידה לא סופית באפס יוצרת נתון תקין לכאורה.

### דרך חלופית

- אפשר לנסח שלושה ענפים באמצעות np.where: מעל הסף, מתחת לסף השלילי ובאמצע. נוסחת sign ו־maximum מבטאת את הסימטריה ישירות.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| נוסחה וקטורית נכונה | 4 |
| תחום הגדרה וצורה | 3 |
| הוכחת תכונות | 3 |
| בדיקות ואי־שינוי | 2 |

### בדיקות פתרון

מצב: passed

גבולות, סימן וחוסר

```python
x = np.array([[-5., -2., -1., 0.], [1., 2., 5., np.inf]])
before = x.copy()
result = soft_threshold(x, 2)
np.testing.assert_allclose(result, [[-3, 0, 0, 0], [0, 0, 3, np.nan]], equal_nan=True)
np.testing.assert_array_equal(x, before)
assert result.shape == x.shape
```

תכונות וקלט ריק

```python
values = np.linspace(-12, 12, 81)
result = soft_threshold(values, 2.5)
assert np.all(np.abs(values - result) <= 2.5 + 1e-12)
assert np.all(result * values >= 0)
np.testing.assert_allclose(soft_threshold(values, 0), values)
assert soft_threshold(np.empty((0, 3)), 1).shape == (0, 3)
assert np.isnan(soft_threshold([np.nan, -np.inf], 1)).all()
```


## שאלה 4: דוח יומי שמבחין בין אפס לבין מידע חסר (20 נקודות)

df כוללת recorded_at ו־units. עמודת הזמן מכילה מחרוזות זמן ללא אזור זמן; units עשויה להכיל טקסט, מספר חסר או מספר שלילי. start ו־end הם תאריכים חוקיים עם start <= end.

א. כתבו daily_usage(df, start, end) המחזירה Series יומית מסוג float, עם אינדקס תאריכים מלא מ־start עד end כולל. יש להמיר זמן ומספר עם errors="coerce", ולהשאיר רק שורות שבהן הזמן חוקי ו־units סופי ואי־שלילי.

ב. סכמו כמה מדידות חוקיות באותו יום, גם אם המקור אינו ממוין. יום שאין בו אף מדידה חוקית נשאר NaN; יום עם מדידה חוקית שערכה 0 חייב להישאר 0.

ג. שורות מחוץ לטווח אינן מופיעות בדוח. אין לשנות את df.

ד. הסבירו מדוע fillna(0) על הדוח עלול לשנות את המסקנה על פעילות המערכת. בדקו גם טווח שאין בו אף שורה חוקית.

### פתרון והסבר

מנקים שורות לפני הצבירה, מאחדים שעות לתאריך באמצעות normalize, ואז מיישרים ללוח יומי מלא בלי למלא את החורים.

```python
import numpy as np
import pandas as pd

def daily_usage(df, start, end):
    work = df.copy()
    work["recorded_at"] = pd.to_datetime(work["recorded_at"], errors="coerce", format="mixed")
    work["units"] = pd.to_numeric(work["units"], errors="coerce")
    valid = work["recorded_at"].notna() & np.isfinite(work["units"]) & work["units"].ge(0)
    work = work.loc[valid].copy()
    work["day"] = work["recorded_at"].dt.normalize()
    daily = work.groupby("day")["units"].sum()
    calendar = pd.date_range(start=start, end=end, freq="D", name="day")
    return daily.reindex(calendar).astype(float)
```

errors="coerce" מאפשרת לזהות קלט פגום במקום לעצור את כל הדוח. np.isfinite מסננת גם אינסוף, שאינו נחשב חסר על ידי notna בלבד. normalize משייך שעות שונות לאותו יום. groupby מסכמת רק מדידות חוקיות; לאחר reindex, תאריך שלא הופיע בקבוצה מקבל NaN. לעומת זאת קבוצה שיש בה אפס חוקי מפיקה 0. היישור ללוח גם מסיר קבוצות מחוץ לטווח המבוקש. ״לא התקבלה מדידה״ ו״התקבלה מדידה אפס״ הן שתי עובדות שונות, ולכן יש לשמור את ההבחנה בדוח.

### רמזים מדורגים

- סינון שורות פגומות חייב להתרחש לפני הסכימה.
- איך הופכים תאריך ושעה ליום אחד בלי למחוק את המידע החסר?
- צרו לוח תאריכים מלא והשתמשו ב־reindex, בלי fillna.

### טעויות נפוצות

- sum על קבוצה ללא מדידות חוקיות עלול ליצור אפס אם השורות לא סוננו מראש.
- notna אינה מסננת אינסוף.
- מיון המקור לבדו אינו מוסיף ימים חסרים.

### דרך חלופית

- אפשר לבצע resample לאחר הגדרת אינדקס זמן, תוך שימוש ב־min_count=1 והגדרת טווח מלא. חשוב לבדוק את אותה מדיניות חוסר במפורש.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| ניקוי זמן ומספר | 5 |
| צבירה והבחנה בין אפס לחוסר | 7 |
| לוח מלא ואי־שינוי | 4 |
| הסבר ובדיקות קצה | 4 |

### בדיקות פתרון

מצב: passed

ימים חסרים, אפס וריבוי מדידות

```python
df = pd.DataFrame({"recorded_at": ["2026-01-03 12:00", "bad", "2026-01-01", "2026-01-03 15:00", "2026-01-02", "2025-12-31", "2026-01-02"], "units": [2, 99, 0, "4", -3, 8, np.inf]})
before = df.copy(deep=True)
result = daily_usage(df, "2026-01-01", "2026-01-04")
np.testing.assert_allclose(result.to_numpy(), [0, np.nan, 6, np.nan], equal_nan=True)
assert list(result.index) == list(pd.date_range("2026-01-01", periods=4))
pd.testing.assert_frame_equal(df, before)
```

אין מדידות חוקיות

```python
empty = pd.DataFrame({"recorded_at": [], "units": []})
result = daily_usage(empty, "2026-02-01", "2026-02-02")
assert len(result) == 2 and result.isna().all()
bad = pd.DataFrame({"recorded_at": ["2026-02-01"], "units": ["missing"]})
assert daily_usage(bad, "2026-02-01", "2026-02-01").isna().all()
```


## שאלה 5: אחוז קבוצתי אחרי מיזוג בעל משמעות (17 נקודות)

results כוללת school_id, passed, tested; כל המונים שלמים ומקיימים 0 <= passed <= tested. ייתכנו כמה שורות לאותו בית ספר. schools כוללת school_id ו־district; כל district הוא מחרוזת שאינה חסרה; השם unmapped שמור למיפוי חסר. מזהה בית ספר צריך להופיע בה לכל היותר פעם אחת.

א. כתבו district_report(results, schools) שממזגת משמאל עם validate="many_to_one". בית ספר שלא נמצא בטבלת המיפוי יקבל district בשם unmapped. מיפוי כפול חייב להיכשל, גם אם שני הערכים זהים.

ב. החזירו טבלה לפי district עם סכומי passed ו־tested ועמודת rate שהיא יחס הסכומים. כאשר tested הקבוצתי אפס, rate יהיה NaN. סדר האינדקס לקסיקוגרפי.

ג. הביאו דוגמה שבה ממוצע האחוזים של בתי הספר שונה מיחס המונים הקבוצתי, והסבירו מי המכנה הנכון.

ד. בדקו מפתח חסר, מיפוי כפול, כמה שורות לאותו בית ספר ומחוז ללא נבחנים.

### פתרון והסבר

מיזוג מאומת מונע שכפול שורות, והמדד הקבוצתי הוא סכום עברו חלקי סכום נבחנו, עם NaN במכנה אפס.

```python
import pandas as pd

def district_report(results, schools):
    joined = results.merge(schools, on="school_id", how="left", validate="many_to_one")
    joined["district"] = joined["district"].fillna("unmapped")
    report = joined.groupby("district", sort=True)[["passed", "tested"]].sum()
    denominator = report["tested"].where(report["tested"].ne(0))
    report["rate"] = report["passed"] / denominator
    return report
```

טבלת מיפוי בעלת שני מופעים לאותו מפתח עלולה להכפיל תוצאות בלי להתריע; validate בודקת את החוזה של המיזוג. left שומרת גם בית ספר ללא מיפוי. לאחר הצבירה, כל נבחן מקבל משקל שווה ביחס הסכומים; ממוצע אחוזי בתי ספר נותן לכל בית ספר אותו משקל בלי קשר לגודלו. למשל 9 מתוך 10 ו־10 מתוך 100 נותנים ממוצע אחוזים 0.5, אך יחד 19 מתוך 110, בערך 0.173. מכנה אפס אינו אחוז הצלחה אפס אלא מדד שאינו מוגדר.

### רמזים מדורגים

- מה קורה למספר השורות במיזוג עם מפתח כפול בטבלת המיפוי?
- חברו מונים ומכנים לפני החילוק.
- הגדירו במפורש גם בית ספר ללא מיפוי וגם מחוז בלי נבחנים.

### טעויות נפוצות

- ממוצע rates בלתי משוקלל עונה על שאלה אחרת.
- inner join מוחק בתי ספר חסרים במקום לדווח עליהם.
- החלפת מכנה אפס ב־1 יוצרת שיעור מדומה.

### דרך חלופית

- אם נתונים מראש רק שיעורים ומספר נבחנים, אפשר לחשב ממוצע משוקלל לפי מספר הנבחנים, בתנאי שהמונה המקורי לא אבד בעיגול.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| קרדינליות המיזוג ומפתחות חסרים | 5 |
| יחס סכומים ומכנה אפס | 6 |
| פרשנות מדד | 3 |
| בדיקות | 3 |

### בדיקות פתרון

מצב: passed

מכנה נכון ושמירת קבוצה לא ממופה

```python
results = pd.DataFrame({"school_id": [1, 1, 2, 3, 4], "passed": [4, 5, 10, 0, 2], "tested": [5, 5, 100, 0, 4]})
schools = pd.DataFrame({"school_id": [1, 2, 3], "district": ["north", "north", "zero"]})
report = district_report(results, schools)
assert list(report.index) == ["north", "unmapped", "zero"]
assert report.loc["north", "passed"] == 19 and report.loc["north", "tested"] == 110
assert abs(report.loc["north", "rate"] - 19 / 110) < 1e-12
assert report.loc["unmapped", "rate"] == .5
assert pd.isna(report.loc["zero", "rate"])
```

מיפוי כפול נדחה

```python
duplicate = pd.DataFrame({"school_id": [1, 1], "district": ["north", "north"]})
try:
    district_report(results, duplicate)
except pd.errors.MergeError:
    pass
else:
    raise AssertionError("duplicate mapping accepted")
```


## שאלה 6: בחירה לקבוצה מובילה עם שוויון בגבול (17 נקודות)

df כוללת region, candidate ו־score. שמות האזור והמועמד הם מחרוזות ואינם חסרים; score מכיל מספרים סופיים או ערכים חסרים. ציון מועמד באזור הוא ממוצע ציוניו הלא חסרים, ורק מועמד עם לפחות שתי תצפיות לא חסרות כשיר. אותו שם מועמד באזורים שונים מייצג שתי מועמדויות נפרדות.

א. כתבו top_candidates(df, k), כאשר k חיובי. בכל אזור ייבחרו המועמדים שנמצאים ב־k המקומות הראשונים לפי ציון, כולל כל מי ששווה לציון שבמקום k. אם יש פחות מ־k כשירים, כולם נבחרים.

ב. החזירו עמודות region, candidate, score, observations, position. position היא דרגת תחרות: 1,1,3 ולא 1,1,2. סדר הפלט: אזור עולה, ציון יורד, שם מועמד עולה.

ג. הסבירו את ההבדל בין k מקומות לבין k ציונים שונים באמצעות ציונים 10,10,9 ו־k=2.

ד. בדקו תצפית חסרה, מועמד לא כשיר, שוויון בגבול ואזור שנותר ריק. אין לשנות את df.

### פתרון והסבר

משתמשים ב־count של ערכים לא חסרים וב־rank(method="min"). דירוג dense היה פותר בעיה אחרת.

```python
import pandas as pd

def top_candidates(df, k):
    grouped = df.groupby(["region", "candidate"], as_index=False).agg(
        score=("score", "mean"), observations=("score", "count"))
    eligible = grouped.loc[grouped["observations"].ge(2)].copy()
    eligible["position"] = eligible.groupby("region")["score"].rank(method="min", ascending=False)
    selected = eligible.loc[eligible["position"].le(k)]
    return selected.sort_values(["region", "score", "candidate"], ascending=[True, False, True]).reset_index(drop=True)
```

הצבירה נעשית לפי שני מפתחות כדי לא לערבב מועמדויות באזורים שונים. count סופרת ציונים ממשיים, ואילו size הייתה כוללת גם שורה חסרה. אחרי סינון הכשירות מחשבים דירוג בתוך כל אזור. rank מסוג min נותנת לכל קבוצת שוויון את המיקום הראשון שהיא תופסת. לכן 10,10,9 מקבלים 1,1,3 ובחירת שני מקומות מחזירה את שני ציוני 10 בלבד. שוויון שמתחיל במקום k נכלל כולו, אף שמספר המועמדים עלול לעלות על k. מיון סופי קובע תוצאה צפויה גם בשוויון.

### רמזים מדורגים

- האם שורה עם ציון חסר צריכה להיחשב כתצפית כשירות?
- חשבונות הדירוג חייבים להתבצע בתוך כל אזור ולא על כל הטבלה.
- בדקו איזו שיטת rank נותנת 1,1,3.

### טעויות נפוצות

- head(k) חותכת שוויון בגבול.
- dense rank בוחרת k ציונים שונים במקום k מקומות.
- שימוש ב־size מכשיר מועמד עם ציון ממשי יחיד ושורה חסרה.

### דרך חלופית

- אפשר למיין בכל אזור ולמצוא את ציון הסף במקום k, ואז לבחור את כל מי שציונו לפחות הסף. יש לטפל בנפרד באזור עם פחות מ־k מועמדים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| צבירה וכשירות | 4 |
| משמעות הדירוג ושוויון בגבול | 6 |
| מיון ואי־שינוי | 4 |
| בדיקות והסבר חלופות | 3 |

### בדיקות פתרון

מצב: passed

שוויון, כשירות וסדר

```python
df = pd.DataFrame({"region": ["N"] * 8 + ["S"] * 6, "candidate": ["A", "A", "B", "B", "C", "C", "D", "D", "X", "X", "Y", "Y", "Z", "Z"], "score": [10, 10, 10, 10, 9, 9, 20, None, 8, 8, 7, 7, 7, 7]})
before = df.copy(deep=True)
result = top_candidates(df, 2)
assert result["candidate"].tolist() == ["A", "B", "X", "Y", "Z"]
assert result["position"].tolist() == [1, 1, 1, 2, 2]
assert result["observations"].tolist() == [2, 2, 2, 2, 2]
pd.testing.assert_frame_equal(df, before)
```

אזור בלי כשירים ושם שחוזר באזור אחר

```python
small = pd.DataFrame({"region": ["A", "B", "B"], "candidate": ["same", "same", "same"], "score": [5., 3., 5.]})
result = top_candidates(small, 9)
assert result["region"].tolist() == ["B"] and result["score"].tolist() == [4.]
assert top_candidates(small.iloc[:1], 1).empty
```


## הערות בקרת איכות

- דרגות הקושי וזמני הפתרון הם הערכות הוראה ויש להתאים אותם לכיתה

</div>
