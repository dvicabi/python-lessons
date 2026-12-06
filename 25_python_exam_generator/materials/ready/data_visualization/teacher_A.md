<div dir="rtl">

# נתונים · המחשה ופרשנות · מבחן עומק

גרסה A · 150 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.

## שאלה 1: תרשים אחוזים שמציג גם את המכנה (16 נקודות)

הפונקציה הנתונה מציגה שיעור השלמה לפי קבוצה. passed ו־tested הן רשימות מספרים שלמים באותו אורך כמו labels, ומתקיים 0 <= passed[i] <= tested[i]. כותרות הקבוצות ייחודיות. ייתכן tested[i]=0.

א. הסבירו שתי בעיות בקוד: בסיס הציר והטיפול בקבוצה ללא תצפיות.

ב. כתבו plot_completion(labels, passed, tested) שמחזירה (fig, ax, rates). צרו עמודה לכל קבוצה, ציר y מ־0 עד 1, תוויות צירים וכותרת. rates תכיל NaN כאשר אין תצפיות; אין להציג זאת כשיעור 0.

ג. הוסיפו טקסט לכל קבוצה: passed/tested, או N/A במקרה של מכנה אפס. אין צורך לשמור קובץ או לפתוח חלון.

ד. הסבירו מדוע שני שיעורים דומים עם מכנים שונים אינם בהכרח ראיה לאותה רמת ודאות.

```python
import numpy as np
import matplotlib.pyplot as plt

def plot_completion(labels, passed, tested):
    rates = np.asarray(passed, dtype=float) / np.asarray(tested, dtype=float)
    rates = np.nan_to_num(rates, nan=0)
    fig, ax = plt.subplots()
    ax.bar(labels, rates)
    ax.set_ylim(0.85, 1)
    return fig, ax, rates
```

### פתרון והסבר

ציר העמודות מתחיל באפס. חוסר תצפיות נשאר NaN ומסומן N/A, והמונה והמכנה מוצגים ליד כל שיעור מוגדר.

```python
import numpy as np
import matplotlib.pyplot as plt

def plot_completion(labels, passed, tested):
    numerators = np.asarray(passed, dtype=float)
    denominators = np.asarray(tested, dtype=float)
    rates = np.full(denominators.shape, np.nan)
    np.divide(numerators, denominators, out=rates, where=denominators > 0)
    fig, ax = plt.subplots()
    ax.bar(labels, rates, color="#287d8e")
    ax.set_ylim(0, 1)
    ax.set_xlabel("Group")
    ax.set_ylabel("Completion rate")
    ax.set_title("Completion with sample size")
    for index in range(len(labels)):
        if denominators[index] > 0:
            text = str(int(numerators[index])) + "/" + str(int(denominators[index]))
            height = float(rates[index])
        else:
            text = "N/A"
            height = 0.03
        ax.text(index, height, text, ha="center", va="bottom")
    fig.tight_layout()
    return fig, ax, rates
```

גובה עמודה נקרא ביחס לבסיסה; חיתוך הציר ל־0.85 עד 1 עלול לנפח הבדל חזותי קטן. כשאין נבחנים או פריטים אין שיעור השלמה מוגדר, ולכן מילוי באפס מציג עובדה אחרת. np.divide עם out ו־where מונעת חילוק במכנה אפס ומשאירה את הסמן החסר. תווית המכנה מאפשרת לראות ש־9/10 ו־90/100 אינם אותו היקף מידע. הדגמת ההבדל אינה מחליפה ניתוח אי־ודאות, ולא ניתן להסיק מובהקות או סיבתיות מגובה העמודות בלבד.

### רמזים מדורגים

- מה מסמלת עמודה בגובה 0 לעומת קבוצה שלא נמדדה?
- אתחלו rates כ־NaN וחלקו רק במקום שבו המכנה חיובי.
- הציגו את גודל המדגם על התרשים, לא רק במסמך נלווה.

### טעויות נפוצות

- מילוי NaN באפס ממציא תוצאת השלמה.
- ציר חתוך בעמודות משנה את היחס החזותי בין הגבהים.
- שיעור יחיד אינו מתאר את כמות המידע שמאחוריו.

### דרך חלופית

- אפשר לבחור תרשים נקודות עם טווחי אי־ודאות אם מחשבים אותם לפי מודל מוגדר. ללא חישוב כזה אין להמציא פסי שגיאה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| אבחון ההטעיה והחוסר | 4 |
| חישוב שיעורים ומדיניות אפס | 4 |
| תרשים ותוויות מאומתים | 5 |
| פרשנות המכנה | 3 |

### בדיקות פתרון

מצב: passed

נתונים וגבולות ציר

```python
fig, ax, rates = plot_completion(["A", "B", "C"], [9, 0, 90], [10, 0, 100])
np.testing.assert_allclose(rates, [.9, np.nan, .9], equal_nan=True)
assert ax.get_ylim() == (0.0, 1.0)
assert ax.get_xlabel() == "Group" and ax.get_ylabel() == "Completion rate"
assert [text.get_text() for text in ax.texts] == ["9/10", "N/A", "90/100"]
assert len(ax.patches) == 3 and np.isnan(ax.patches[1].get_height())
plt.close(fig)
```

כל הקבוצות ללא מדידות

```python
fig, ax, rates = plot_completion(["X", "Y"], [0, 0], [0, 0])
assert np.isnan(rates).all()
assert [text.get_text() for text in ax.texts] == ["N/A", "N/A"]
plt.close(fig)
```


## שאלה 2: אותו ממוצע ושתי התפלגויות שונות (16 נקודות)

בטבלת מדידות יש group ו־value, ושתי קבוצות A ו־B. ערכי A הם 4,5,5,5,6 וערכי B הם 1,1,5,9,9. כל שורה היא תצפית נפרדת, גם כשערכים חוזרים.

א. חשבו את ממוצע כל קבוצה והסבירו מדוע תרשים של ממוצעים בלבד אינו עונה על שאלת הפיזור.

ב. כתבו plot_distributions(df) המחזירה (fig, ax). הציגו boxplot ולצדו, על אותו ציר, את כל התצפיות ב־stripplot עם jitter=False, בסדר A ואז B. הוסיפו כותרת ותוויות. אין להסיר כפילויות מדידה.

ג. ציינו שתי תכונות שהתרשים מאפשר להשוות ותכונה שאי אפשר לקבוע בוודאות על האוכלוסייה מתוך חמש תצפיות בלבד.

ד. הסבירו את החיסרון בהצגת נקודות חופפות ואת היתרון שבשמירת התצפיות עצמן לצד תקציר הרבעונים.

### פתרון והסבר

שני הממוצעים הם 5. קבוצה A מרוכזת סביב 5, ואילו B מפוזרת יותר במדגם. תרשים משולב משמר גם את תקציר ההתפלגות וגם את התצפיות.

```python
import matplotlib.pyplot as plt
import seaborn as sns

def plot_distributions(df):
    fig, ax = plt.subplots()
    order = ["A", "B"]
    sns.boxplot(data=df, x="group", y="value", order=order, color="#b9dfe4", ax=ax)
    sns.stripplot(data=df, x="group", y="value", order=order, jitter=False, color="#18374a", size=6, ax=ax)
    ax.set_xlabel("Group")
    ax.set_ylabel("Measured value")
    ax.set_title("Distribution and individual observations")
    fig.tight_layout()
    return fig, ax
```

ממוצע אינו מזהה פיזור: שתי הרשימות מסתכמות ל־25 אך טווחי הערכים והפיזור שונים. boxplot מציג חציון ורבעונים; stripplot מציג תצפיות יחידות. jitter=False מבטיח שהתצוגה לא תוסיף הסטה אקראית, אך נקודות זהות חופפות ולכן מספרן אינו תמיד קריא מהתמונה לבדה. אין למחוק אותן מפני שהן מדידות נפרדות. אפשר לתאר את המדגם, אך אין להסיק ממנו לבדו הבדל מובהק באוכלוסייה או צורה מדויקת של צפיפות ההתפלגות.

### רמזים מדורגים

- שוו בין טווח הערכים לבין הממוצע בכל קבוצה.
- שני התרשימים צריכים לקבל אותו ax ואותו סדר קבוצות.
- חזרה על ערך אינה בהכרח כפילות שיש לנקות.

### טעויות נפוצות

- drop_duplicates מוחקת תצפיות חוקיות ומשנה את התפלגות המדגם.
- גרף עמודות של ממוצע מסתיר את ההבדל שהשאלה מבקשת לחקור.
- תיאור חמש המדידות אינו הוכחה לתכונת האוכלוסייה.

### דרך חלופית

- אפשר להשתמש ב־swarmplot כדי לצמצם חפיפה, תוך שמירה על ערכי y; במדגם קטן הוא יכול להציג את מספר התצפיות בצורה ברורה יותר.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| ניתוח פיזור וממוצע | 4 |
| תרשים משולב ושמירת תצפיות | 6 |
| סדר ותוויות | 2 |
| גבולות פרשנות | 4 |

### בדיקות פתרון

מצב: passed

שמירת כל התצפיות ותוויות

```python
import pandas as pd
df = pd.DataFrame({"group": ["A"] * 5 + ["B"] * 5, "value": [4, 5, 5, 5, 6, 1, 1, 5, 9, 9]})
fig, ax = plot_distributions(df)
assert len(df) == 10
assert [tick.get_text() for tick in ax.get_xticklabels()] == ["A", "B"]
assert sum(len(collection.get_offsets()) for collection in ax.collections) == 10
assert ax.get_xlabel() == "Group" and ax.get_ylabel() == "Measured value"
assert df.groupby("group")["value"].mean().tolist() == [5., 5.]
plt.close(fig)
```

סדר מקור לא משנה סדר צירים

```python
fig, ax = plot_distributions(df.iloc[::-1])
assert [tick.get_text() for tick in ax.get_xticklabels()] == ["A", "B"]
assert sum(len(collection.get_offsets()) for collection in ax.collections) == 10
plt.close(fig)
```


## שאלה 3: פער מדידה אינו קו רציף (16 נקודות)

df כוללת day ו־value. התאריכים חוקיים וללא אזור זמן; value מספרי ויכול להיות חסר. ייתכנו כמה מדידות לאותו יום. start ו־end תאריכים חוקיים עם start <= end.

א. השלימו plot_daily_signal(df, start, end). יש לחשב ממוצע של המדידות הלא חסרות בכל יום וליישר ללוח יומי מלא. יום ללא מדידה נשאר NaN. החזירו (daily, fig, ax).

ב. הציגו קו עם סימני נקודות. אין לבצע מילוי קדימה, אינטרפולציה או fillna(0), כדי שהקו ייקטע ביום חסר.

ג. עבור מדידות 10 ביום הראשון ו־18 ביום השלישי, כתבו מה ידוע ומה אינו ידוע על היום השני. הסבירו מדוע חיבור נקודות המקור בלבד עלול לרמוז על רציפות שלא נמדדה.

ד. הוסיפו כותרת ותוויות ובדקו שהמערך שנמסר לקו כולל גם את היום החסר.

```python
import pandas as pd
import matplotlib.pyplot as plt

def plot_daily_signal(df, start, end):
    work = df.copy()
    work["day"] = pd.to_datetime(work["day"]).dt.normalize()
    means = ...
    calendar = ...
    daily = ...
    fig, ax = plt.subplots()
    ...
    return daily, fig, ax
```

### פתרון והסבר

ביום השני נשמר NaN והקו נקטע. אין בסיס לקבוע שערכו 0, 10, 14 או 18 ללא הנחת השלמה נוספת.

```python
import pandas as pd
import matplotlib.pyplot as plt

def plot_daily_signal(df, start, end):
    work = df.copy()
    work["day"] = pd.to_datetime(work["day"]).dt.normalize()
    means = work.groupby("day")["value"].mean()
    calendar = pd.date_range(start, end, freq="D", name="day")
    daily = means.reindex(calendar)
    fig, ax = plt.subplots()
    ax.plot(daily.index, daily.to_numpy(), marker="o", color="#287d8e")
    ax.set_xlabel("Day")
    ax.set_ylabel("Daily mean signal")
    ax.set_title("Daily measurements; gaps remain missing")
    fig.autofmt_xdate()
    fig.tight_layout()
    return daily, fig, ax
```

groupby יוצרת ממוצעים רק עבור ימים שמופיעים בנתונים. reindex מוסיפה גם ימים שאינם קיימים במקור, וזו הפעולה שמאפשרת לקו לדעת שיש פער. Matplotlib אינה מחברת מקטע דרך NaN. אילו היינו מציירים רק את שתי נקודות המקור, היה מתקבל מקטע ישר הנראה כמו מגמה רציפה. ניתן להציע אינטרפולציה במסגרת ניתוח אחר, אך אז צריך לציין את ההנחה ולהבחין בין מדידה לבין אומדן. כאן מטרת התרשים היא לשמור את אי־הידיעה.

### רמזים מדורגים

- הממוצע היומי והלוח היומי המלא הם שני שלבים שונים.
- רק הוספת יום עם NaN תאפשר לקו להציג פער מפורש.
- בדקו את ydata של הקו ולא רק את מספר שורות טבלת המקור.

### טעויות נפוצות

- מיון לפי תאריך אינו מוסיף יום חסר.
- אינטרפולציה אוטומטית משנה את משמעות התצוגה.
- ציור טבלת המקור במקום daily עוקף את שלב השלמת לוח התאריכים.

### דרך חלופית

- אפשר להציג רק נקודות ללא קו; כך מצמצמים רמז לרציפות. עדיין מועיל להציג את כל טווח הזמן ואת מדיניות החוסר.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| צבירה ולוח תאריכים | 5 |
| שמירת הפער בפועל בקו | 5 |
| פרשנות מדידה מול אומדן | 4 |
| בדיקות ותוויות | 2 |

### בדיקות פתרון

מצב: passed

פער בקו וצבירה יומית

```python
import numpy as np
df = pd.DataFrame({"day": ["2026-03-03", "2026-03-01", "2026-03-03"], "value": [16., 10., 20.]})
daily, fig, ax = plot_daily_signal(df, "2026-03-01", "2026-03-03")
np.testing.assert_allclose(daily.to_numpy(), [10, np.nan, 18], equal_nan=True)
np.testing.assert_allclose(ax.lines[0].get_ydata(), [10, np.nan, 18], equal_nan=True)
assert len(ax.lines[0].get_xdata()) == 3
assert ax.lines[0].get_marker() == "o"
plt.close(fig)
```

טווח ריק ממדידות

```python
daily, fig, ax = plot_daily_signal(df, "2026-04-01", "2026-04-02")
assert daily.isna().all() and len(ax.lines[0].get_ydata()) == 2
plt.close(fig)
```


## שאלה 4: מפת מתאם שאינה מעלימה סימן או חוסר (16 נקודות)

df מכילה עמודות מספריות בלבד, ויכולה לכלול עמודה קבועה. שורות הן תצפיות מאותו מחקר תיאורי. הקוד הנתון יוצר מפת מתאם.

א. זהו שלוש בעיות: תחום הצבע, הטיפול במתאם שאינו מוגדר, והיעדר הסבר למשמעות המדד.

ב. כתבו plot_correlations(df) המחזירה (correlation, fig, ax). השתמשו במתאם Pearson, במפת צבעים מתבדרת סביב 0, בתחום קבוע ‎-1 עד 1, בתאים מרובעים ובהצגת מספרים בשתי ספרות אחרי הנקודה. תאים שאינם מוגדרים יישארו ממוסכים.

ג. הסבירו מדוע מתאם של עמודה קבועה אינו 0.

ד. תארו גורם משותף אפשרי שיכול להסביר מתאם בין visitors לבין cups, בלי להסיק שהאחד גורם לשני. אין לטעון שמפת חום מוכיחה סיבתיות.

```python
import matplotlib.pyplot as plt
import seaborn as sns

def plot_correlations(df):
    correlation = df.corr(numeric_only=True).fillna(0)
    fig, ax = plt.subplots()
    sns.heatmap(correlation, vmin=0, vmax=1, annot=True, ax=ax)
    return correlation, fig, ax
```

### פתרון והסבר

שומרים מתאמים שליליים בטווח הצבע, ולא מחליפים מתאם בלתי מוגדר במתאם אפס.

```python
import matplotlib.pyplot as plt
import seaborn as sns

def plot_correlations(df):
    correlation = df.corr(method="pearson", numeric_only=True)
    fig, ax = plt.subplots()
    sns.heatmap(correlation, mask=correlation.isna(), vmin=-1, vmax=1,
                center=0, cmap="vlag", square=True, annot=True, fmt=".2f", ax=ax)
    ax.set_title("Pearson correlation; undefined cells are blank")
    fig.tight_layout()
    return correlation, fig, ax
```

Pearson מחלק בקנה מידה שתלוי בסטיית התקן של כל משתנה. לעמודה קבועה סטיית תקן אפס ולכן המתאם אינו מוגדר; אפס היה אומר קשר ליניארי אפסי שניתן היה לחשב. תחום 0 עד 1 אינו מתאים למדד שיכול להיות שלילי, ומרכז 0 עם צבעים מתבדרים מאפשר להבחין בכיוון. למשל יום אירוע יכול להגדיל הן את מספר המבקרים והן את מספר כוסות השתייה. טבלת המתאמים מתארת קשר במדגם ולא בודקת את ההסבר הזה או מוכיחה השפעה סיבתית.

### רמזים מדורגים

- מהם הערך הקטן והגדול שמתאם Pearson יכול לקבל?
- בדקו מה נמצא במכנה של נוסחת המתאם עבור עמודה קבועה.
- מסכה משמרת חוסר, בעוד fillna משנה אותו למספר.

### טעויות נפוצות

- צבע יחיד לערכים שליליים ואפס מסתיר כיוון קשר.
- fillna(0) הופכת חוסר במידע לטענה כמותית.
- מיון זוגות לפי מתאם אינו ניסוי לבדיקת סיבתיות.

### דרך חלופית

- אפשר לצרף scatterplot לכל זוג מרכזי כדי לזהות חריגים או קשר לא ליניארי שמתאם יחיד מסתיר.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| אבחון שלוש הבעיות | 4 |
| צבעים, מסכה ואנוטציות | 6 |
| הסבר עמודה קבועה | 3 |
| פרשנות לא סיבתית | 3 |

### בדיקות פתרון

מצב: passed

תחום, סימן ומסכה

```python
import numpy as np
import pandas as pd
df = pd.DataFrame({"visitors": [1., 2., 3., 4.], "cups": [2., 4., 6., 8.], "free_seats": [9., 8., 7., 6.], "constant": [5., 5., 5., 5.]})
correlation, fig, ax = plot_correlations(df)
assert correlation.loc["visitors", "free_seats"] == -1
assert correlation["constant"].isna().all()
assert ax.collections[0].get_clim() == (-1.0, 1.0)
assert np.ma.getmaskarray(ax.collections[0].get_array()).sum() == 7
assert "-1.00" in [text.get_text() for text in ax.texts]
plt.close(fig)
```


## שאלה 5: מסקנה שמתהפכת כאשר מפרידים רמות קושי (18 נקודות)

נמדדו שתי שיטות עבודה A ו־B בשתי רמות משימה easy ו־hard. הנתונים הם: A/easy: 9 הצלחות מתוך 10; A/hard: 30 מתוך 100; B/easy: 80 מתוך 100; B/hard: 2 מתוך 10.

א. חשבו שיעור הצלחה כולל לכל שיטה ושיעור בכל רמת קושי. הסבירו כיצד הדירוג הכולל יכול להתהפך ביחס לדירוג בתוך כל רמה.

ב. כתבו compare_mixes(df), כאשר df מכילה method, level, passed, tested בדיוק בארבע השורות הללו. החזירו (summary, fig, ax): summary תכיל observed שהוא יחס המונים הכולל, ו־equal_mix שהוא ממוצע שני שיעורי הרמות עם משקל שווה. האינדקס A ואז B.

ג. ציירו לכל שיטה שתי עמודות, עם מקרא וציר שיעורים 0 עד 1. זהו השוואת תערובות, ולא אומדן סיבתי.

ד. ציינו את ההנחה שבבחירת משקלים שווים ואת המידע הנוסף שהיה דרוש לטענה על השפעת השיטה.

### פתרון והסבר

כולל: A=39/110≈0.355, B=82/110≈0.745. בתוך easy: ‏A=0.9 ו־B=0.8; בתוך hard: ‏A=0.3 ו־B=0.2. במשקלי רמות שווים: A=0.6 ו־B=0.5.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def compare_mixes(df):
    work = df.copy()
    work["rate"] = work["passed"] / work["tested"]
    totals = work.groupby("method")[["passed", "tested"]].sum()
    summary = pd.DataFrame(index=["A", "B"])
    summary["observed"] = totals["passed"] / totals["tested"]
    summary["equal_mix"] = work.groupby("method")["rate"].mean()
    positions = np.arange(2)
    fig, ax = plt.subplots()
    ax.bar(positions - .18, summary["observed"], width=.36, label="Observed mix")
    ax.bar(positions + .18, summary["equal_mix"], width=.36, label="Equal level weights")
    ax.set_xticks(positions, ["A", "B"])
    ax.set_ylim(0, 1)
    ax.set_xlabel("Method")
    ax.set_ylabel("Success rate")
    ax.set_title("Reported rate depends on task mix")
    ax.legend()
    fig.tight_layout()
    return summary, fig, ax
```

A קיבלה בעיקר משימות קשות ו־B בעיקר קלות. יחס המונים הכולל משקלל לפי התערובת שנצפתה בכל שיטה, ולכן אינו משווה אותה תערובת. equal_mix עונה על שאלה מוגדרת אחרת: מה ממוצע שני השיעורים אם לכל רמה ניתן חצי מהמשקל. גם לאחר תקנון כזה ייתכנו הבדלים אחרים בין המשתמשים או המשימות, ולכן אין זו הוכחת השפעה סיבתית. כדי לטעון להשפעה צריך תכנון השוואה מתאים, מידע על הקצאה ומשתנים רלוונטיים, וניתוח אי־ודאות. המקרא חיוני מפני ששתי סדרות העמודות מייצגות חישובים שונים.

### רמזים מדורגים

- חברו את המונים והמכנים בכל שיטה לפני חישוב השיעור הכולל.
- השוו כמה משימות קשות קיבלה כל שיטה.
- ממוצע שתי הרמות נותן תערובת משותפת, אך הוא מבוסס על בחירת משקלים.

### טעויות נפוצות

- מסקנה על עדיפות מתוך היחס הכולל מתעלמת מתערובת המשימות.
- הצגת equal_mix בלי לציין את המשקלים מסתירה הנחת ניתוח.
- תקנון לשתי רמות בלבד אינו מבטיח השוואה סיבתית.

### דרך חלופית

- אפשר להציג תרשים נפרד לכל רמת קושי ולהימנע בכלל משיעור מאוחד, או להשתמש במשקלי אוכלוסיית יעד שהוגדרו מראש.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| חישוב כל השיעורים | 5 |
| הסבר ההיפוך והתערובת | 5 |
| מימוש ותרשים תואם | 4 |
| הנחות וגבולות ההסקה | 4 |

### בדיקות פתרון

מצב: passed

שני סוגי המשקל והתרשים

```python
df = pd.DataFrame({"method": ["A", "A", "B", "B"], "level": ["easy", "hard", "easy", "hard"], "passed": [9, 30, 80, 2], "tested": [10, 100, 100, 10]})
summary, fig, ax = compare_mixes(df)
np.testing.assert_allclose(summary["observed"], [39 / 110, 82 / 110])
np.testing.assert_allclose(summary["equal_mix"], [.6, .5])
assert ax.get_ylim() == (0.0, 1.0) and len(ax.patches) == 4
assert [text.get_text() for text in ax.get_legend().get_texts()] == ["Observed mix", "Equal level weights"]
plt.close(fig)
```


## שאלה 6: לוח השוואת המתנה עם עקבות ניקוי (18 נקודות)

טבלת ביקורים כוללת visit_id, branch, wait, service. הסניפים הם A ו־B; wait ו־service עשויים להגיע כטקסט. מדידה חוקית היא בסניף מוכר, עם wait בין 0 ל־30 כולל ו־service חיובי; שני המספרים סופיים. אם visit_id חוזר, שומרים את ההופעה החוקית הראשונה בלבד. מזהי ביקור אינם חסרים.

א. כתבו waiting_dashboard(df) המחזירה (clean, removed, fig, axes). נקו מספרים עם errors="coerce", סננו רשומות לא חוקיות ורק אחר כך הסירו מזהים חוזרים. removed הוא מספר שורות המקור שלא הופיעו ב־clean. אם לא נותרו מדידות חוקיות, החזירו טבלה ריקה ושתי חלוניות עם הודעת No valid visits במקום גרפים.

ב. בחלונית הראשונה הציגו התפלגות wait לכל סניף באותם גבולות תאים: 0,5,10,15,20,25,30. השתמשו ב־histplot עם stat="probability" ו־common_norm=False כדי להשוות סניפים בגדלים שונים.

ג. בחלונית השנייה הציגו scatterplot של wait מול service, עם אותם צבעי סניפים. הוסיפו מקרא, כותרות ותוויות.

ד. הסבירו איזה מידע אובד בנרמול לכל סניף ומדוע דיווח removed צריך להופיע לצד מסקנות מהתרשים. אין להסיק שזמן שירות ארוך גורם להמתנה ארוכה.

### פתרון והסבר

מנקים לפני בחירת ההופעה הראשונה, משווים התפלגויות באותם תאים, ומדווחים כמה שורות הוסרו.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def waiting_dashboard(df):
    work = df.copy()
    work["wait"] = pd.to_numeric(work["wait"], errors="coerce")
    work["service"] = pd.to_numeric(work["service"], errors="coerce")
    valid = (work["branch"].isin(["A", "B"]) & np.isfinite(work["wait"])
             & np.isfinite(work["service"]) & work["wait"].between(0, 30)
             & work["service"].gt(0))
    clean = work.loc[valid].drop_duplicates("visit_id", keep="first").copy()
    removed = len(df) - len(clean)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    palette = {"A": "#287d8e", "B": "#bc6b37"}
    if not clean.empty:
        sns.histplot(data=clean, x="wait", hue="branch", hue_order=["A", "B"],
                     bins=[0, 5, 10, 15, 20, 25, 30], stat="probability", common_norm=False,
                     element="step", fill=False, palette=palette, ax=axes[0])
        sns.scatterplot(data=clean, x="wait", y="service", hue="branch", hue_order=["A", "B"],
                        palette=palette, ax=axes[1])
    else:
        axes[0].text(.5, .5, "No valid visits", ha="center", transform=axes[0].transAxes)
        axes[1].text(.5, .5, "No valid visits", ha="center", transform=axes[1].transAxes)
    axes[0].set_xlabel("Wait (minutes)")
    axes[0].set_ylabel("Within-branch proportion")
    axes[0].set_title("Same bins, separate normalization")
    axes[1].set_xlabel("Wait (minutes)")
    axes[1].set_ylabel("Service (minutes)")
    axes[1].set_title("Association in recorded visits")
    fig.tight_layout()
    return clean, removed, fig, axes
```

סינון לפני drop_duplicates חשוב: הופעה פגומה של ביקור אינה אמורה לחסום הופעה חוקית מאוחרת שלו. common_norm=False נותן לכל סניף התפלגות שסכומה 1, ולכן סניף גדול אינו משתלט על הציר רק בגלל גודל המדגם. מצד שני, הנרמול מסתיר את מספר הביקורים המוחלט, ולכן יש להציג אותו בדוח נלווה. גבולות משותפים מונעים השוואת תאים שונים. removed מתעד את השפעת הניקוי, אך אינו מוכיח שהניקוי נטול הטיה; אם שורות חסרות מרוכזות בסניף מסוים, התמונה עשויה להשתנות. תרשים הפיזור מתאר קשר ואינו קובע את כיוונו או סיבתו. במקרה שאין שורות חוקיות, הודעת חוסר מפורשת עדיפה על תרשים ריק שנראה כמו אפס ביקורים; אין לנסות לחשב התפלגות מנורמלת של אוסף ריק.

### רמזים מדורגים

- מה קורה אם ההופעה הראשונה של ביקור פגומה והשנייה חוקית?
- אותם bins ונרמול נפרד הם שתי החלטות שונות.
- שמרו את טבלת clean והספירה כדי שאפשר יהיה לבקר את התמונה.

### טעויות נפוצות

- הסרת כפילויות לפני הסינון עלולה לאבד ביקור שיש לו הופעה חוקית.
- בחירת bins נפרדת לכל סניף מקשה על השוואה.
- נרמול משותף משלב את גודל הסניף ואת צורת ההתפלגות.

### דרך חלופית

- אפשר להוסיף טבלת מספר ביקורים לכל סניף או להציג גם תרשים ספירות. כך מבחינים בין נפח הפעילות לבין צורת ההתפלגות.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| ניקוי, סדר פעולות ועקבות | 5 |
| השוואת התפלגויות תקפה | 5 |
| שתי חלוניות עקביות | 4 |
| פרשנות ומידע חסר | 4 |

### בדיקות פתרון

מצב: passed

ניקוי קודם לכפילויות ומבנה התרשים

```python
df = pd.DataFrame({"visit_id": [1, 1, 2, 3, 4, 5, 6], "branch": ["A", "A", "A", "B", "B", "X", "B"], "wait": ["bad", "5", 10, 15, 30, 3, -1], "service": [2, 3, 4, 6, 8, 2, 1]})
before = df.copy(deep=True)
clean, removed, fig, axes = waiting_dashboard(df)
assert clean["visit_id"].tolist() == [1, 2, 3, 4] and removed == 3
assert clean["wait"].tolist() == [5, 10, 15, 30]
assert len(fig.axes) == 2 and len(axes[0].lines) == 2
assert len(axes[1].collections[0].get_offsets()) == 4
np.testing.assert_array_equal(axes[0].lines[0].get_xdata(), axes[0].lines[1].get_xdata())
assert axes[0].get_ylabel() == "Within-branch proportion"
pd.testing.assert_frame_equal(df, before)
plt.close(fig)
```

כל הנתונים נפסלים וסניף יחיד

```python
bad = pd.DataFrame({"visit_id": [1, 2], "branch": ["A", "X"], "wait": ["bad", 4], "service": [2, 3]})
clean, removed, fig, axes = waiting_dashboard(bad)
assert clean.empty and removed == 2 and len(fig.axes) == 2
plt.close(fig)
one = pd.DataFrame({"visit_id": [1, 2], "branch": ["A", "A"], "wait": [0, 30], "service": [1, 2]})
clean, removed, fig, axes = waiting_dashboard(one)
assert len(clean) == 2 and removed == 0
assert len(axes[1].collections[0].get_offsets()) == 2
plt.close(fig)
```


## הערות בקרת איכות

- דרגות הקושי וזמני הפתרון הם הערכות הוראה ויש להתאים אותם לכיתה

</div>
