<div dir="rtl">

# אקדמיה · Python מתקדם · מבחן עומק

גרסה A · 175 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: סדר ירושה הוא חלק מחוזה העיבוד (13 נקודות)

פתרו על הנייר, ללא הרצת הקוד.

א. בנו בעצמכם טבלת מעקב של value ושל trail לכל כניסה וחזרה ממתודה, וכתבו את ארבע שורות הפלט המדויקות.

ב. כתבו את סדר חיפוש המתודות עבור כל אחת משתי מחלקות הצינור. הסבירו מדוע super בתוך Add אינו תמיד מפנה ל־Base.

ג. אם מחליפים רק את הקריאה super().transform בתוך Add בקריאה Base.transform(self, value + 3, trail), איזו שכבה תידלג ב־AddThenDouble? הסבירו את הפגיעה בהרכבה שיתופית.

ד. הציעו בדיקה שאינה מסתפקת בתוצאה המספרית, אלא גם מגלה דילוג על שכבה.

```python
class Base:
    def transform(self, value, trail):
        trail.append("base:" + str(value))
        return value

class Add(Base):
    def transform(self, value, trail):
        trail.append("add:" + str(value))
        result = super().transform(value + 3, trail)
        trail.append("add-done")
        return result

class Double(Base):
    def transform(self, value, trail):
        trail.append("double:" + str(value))
        result = super().transform(value * 2, trail)
        trail.append("double-done")
        return result

class AddThenDouble(Add, Double):
    pass

class DoubleThenAdd(Double, Add):
    pass

first = []
second = []
print(AddThenDouble().transform(5, first))
print(first)
print(DoubleThenAdd().transform(5, second))
print(second)
```

### פתרון והסבר

```text
16
['add:5', 'double:8', 'base:16', 'double-done', 'add-done']
13
['double:5', 'add:10', 'base:13', 'add-done', 'double-done']
```

```python
class Base:
    def transform(self, value, trail):
        trail.append("base:" + str(value))
        return value

class Add(Base):
    def transform(self, value, trail):
        trail.append("add:" + str(value))
        result = super().transform(value + 3, trail)
        trail.append("add-done")
        return result

class Double(Base):
    def transform(self, value, trail):
        trail.append("double:" + str(value))
        result = super().transform(value * 2, trail)
        trail.append("double-done")
        return result

class AddThenDouble(Add, Double):
    pass

class DoubleThenAdd(Double, Add):
    pass

first = []
second = []
print(AddThenDouble().transform(5, first))
print(first)
print(DoubleThenAdd().transform(5, second))
print(second)
```

סדר המחלקות הראשון הוא AddThenDouble, Add, Double, Base, object. Add מעבירה 8 ל־Double, Double מעבירה 16 ל־Base, והחזרות נרשמות בסדר הפוך. סדר המחלקות השני הוא DoubleThenAdd, Double, Add, Base, object. כאן Double מעבירה 10 ל־Add שמוסיפה 3, ולכן מתקבל 13. super ממשיך אחרי המחלקה שבה נכתבה המתודה בתוך סדר חיפוש המתודות של האובייקט בפועל. קריאה מפורשת ל־Base מתוך Add מדלגת על Double בצינור הראשון; בדיקת trail מגלה זאת גם בקלט שבו שתי דרכי חישוב עשויות להתלכד.

### רמזים מדורגים

- כתבו קודם את סדר המחלקות, ואז עברו על הקריאות.
- יש להבחין בין פעולות לפני super לבין פעולות שמתרחשות בזמן החזרה.
- בצינור הראשון התוספת קודמת להכפלה; בצינור השני הסדר מתהפך.

### טעויות נפוצות

- פירוש super כ״האב שמופיע בכותרת המחלקה״ אינו מספיק בירושה מרובה.
- רישום add-done לפני החזרה מהמתודה הבאה משנה את סדר הפלט.
- תוצאה מספרית נכונה לבדה אינה מוכיחה שכל השכבות הופעלו.

### דרך חלופית

- אפשר להרכיב פונקציות במפורש במקום ירושה מרובה. סדר ההרכבה עדיין חלק מהחוזה ויש לבדוק אותו.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| מעקב ופלט מדויק | 5 |
| הסבר MRO ו־super | 4 |
| ניתוח הדילוג | 3 |
| בדיקת מסלול עצמאית | 1 |

### בדיקות פתרון

מצב: passed

קלט נוסף ובדיקת מסלול

```python
trace = []
assert AddThenDouble().transform(-3, trace) == 0
assert trace == ["add:-3", "double:0", "base:0", "double-done", "add-done"]
trace2 = []
assert DoubleThenAdd().transform(0, trace2) == 3
assert trace2 == ["double:0", "add:0", "base:3", "add-done", "double-done"]
```


## שאלה 2: שני קוראים לאותו אוסף חלונות (15 נקודות)

WindowSeries(values, width) הוא אוסף חלונות רציפים באורך width. כל חלון מוחזר כ־tuple. width הוא מספר שלם. ברוחב שאינו חיובי יש להעלות ValueError; ברוחב חיובי גדול מאורך הנתונים אין חלונות.

א. הקוד הנתון מחזיר את עצמו כאיטרטור. הדגימו כשל בשתי סריקות עוקבות ובשני איטרטורים שנצרכים לסירוגין.

ב. תקנו כך שכל iter(series) יחזיר סריקה עצמאית. האוסף ישמור צילום רדוד של values בזמן הבנייה, כך ששינוי רשימת המקור לא יוסיף איברים לסריקות.

ג. הסבירו את ההבדל בין אוסף שניתן לסריקה חוזרת לבין איטרטור חד־פעמי.

ד. נתחו זיכרון נוסף בזמן סריקה בלי להמיר מראש את כל החלונות לרשימה. התייחסו לעלות העתקת חלון בגודל width.

```python
class WindowSeries:
    def __init__(self, values, width):
        self._values = values
        self._width = width
        self._position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._position + self._width > len(self._values):
            raise StopIteration
        start = self._position
        self._position += 1
        return tuple(self._values[start:start + self._width])
```

### פתרון והסבר

האוסף שומר רק את הנתונים והרוחב. כל קריאה ל־__iter__ יוצרת generator עם אינדקס סריקה משלו.

```python
class WindowSeries:
    def __init__(self, values, width):
        if width < 1:
            raise ValueError("width must be positive")
        self._values = list(values)
        self._width = width

    def __iter__(self):
        for index in range(len(self._values) - self._width + 1):
            yield tuple(self._values[index:index + self._width])
```

בקוד השגוי _position שייך לאוסף, ולכן שני צרכנים מתחרים על אותו מצב. גם סריקה שנייה מתחילה אחרי הסוף. הפתרון מעביר את מצב הסריקה למסגרת של generator חדש. רשימת המקור מועתקת בבנאי ולכן שינוי אורכה לא משנה את האוסף; זו העתקה רדודה, ואיברים משתנים עצמם עדיין עשויים להיות משותפים. האוסף עולה O(n) זיכרון, ולכל סריקה מצב קבוע וחלון מוחזר באורך w. כאשר w<=n, יצירת n-w+1 חלונות עולה O((n-w+1)w); אין לטעון ל־O(n) אם w אינו קבוע.

### רמזים מדורגים

- מי מחזיק כרגע במיקום הסריקה?
- יצירת generator בתוך __iter__ נותנת לכל קריאה מסגרת נפרדת.
- מספר התחלות החלון האפשריות הוא max(0, n-width+1).

### טעויות נפוצות

- איפוס _position בתוך __iter__ פותר סריקה שנייה אך עדיין שובר שתי סריקות מקבילות.
- החזרת חתיכת list אינה מקיימת את סוג הפלט tuple.
- העתקת רשימת המקור אינה העתקה עמוקה של איבריה.

### דרך חלופית

- אפשר לכתוב מחלקת WindowIterator נפרדת עם __next__; כל __iter__ תיצור מופע חדש שמצביע לצילום הנתונים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| אבחון מצב משותף | 4 |
| איטרטורים עצמאיים וחלונות נכונים | 5 |
| צילום קלט ומקרי קצה | 3 |
| הסבר פרוטוקול ועלות | 3 |

### בדיקות פתרון

מצב: passed

סריקות עצמאיות

```python
source = [1, 2, 3, 4]
series = WindowSeries(source, 2)
source.append(5)
left, right = iter(series), iter(series)
assert next(left) == (1, 2)
assert next(left) == (2, 3)
assert next(right) == (1, 2)
assert list(series) == [(1, 2), (2, 3), (3, 4)]
assert list(series) == [(1, 2), (2, 3), (3, 4)]
```

רוחב וקלט ריק

```python
assert list(WindowSeries([], 1)) == []
assert list(WindowSeries([7], 2)) == []
assert list(WindowSeries([7], 1)) == [(7,)]
try:
    WindowSeries([1], 0)
except ValueError:
    pass
else:
    raise AssertionError("nonpositive width accepted")
```


## שאלה 3: עומס שיא על קטעים חצי פתוחים (21 נקודות)

כל פעילות מיוצגת בשלשה (start, stop, weight), כאשר start < stop ו־weight חיובי. הפעילות חלה בקטע [start, stop): ברגע stop היא כבר אינה פעילה. כל הנתונים שלמים.

א. כתבו peak_load(intervals) המחזירה (peak, spans), כאשר peak הוא סכום המשקלים המרבי ו־spans היא רשימת כל קטעי הזמן המרביים שבהם עומס זה מתקיים. יש לאחד קטעים צמודים בעלי אותו עומס שיא. בקלט ריק החזירו (0, []).

ב. אין לסרוק כל דקה; הפרשי זמנים עשויים להיות גדולים מאוד. מותר למיין את נקודות השינוי.

ג. הראו מדוע טיפול בתחילת פעילות לפני סיום פעילות באותו זמן עלול ליצור שיא מדומה.

ד. נתחו זמן וזיכרון והציגו בדיקות לשני שיאים נפרדים, החלפה באותו רגע ופעילויות חופפות זהות.

### פתרון והסבר

מרכזים שינוי נטו לכל זמן, סורקים זמנים ממוינים, ומשייכים את העומס לאחר השינוי לקטע עד נקודת השינוי הבאה.

```python
def peak_load(intervals):
    changes = {}
    for start, stop, weight in intervals:
        changes[start] = changes.get(start, 0) + weight
        changes[stop] = changes.get(stop, 0) - weight
    times = sorted(changes)
    load = 0
    peak = 0
    spans = []
    for index in range(len(times) - 1):
        start = times[index]
        stop = times[index + 1]
        load += changes[start]
        if load > peak:
            peak = load
            spans = [(start, stop)]
        elif load == peak and peak > 0:
            if spans and spans[-1][1] == start:
                spans[-1] = (spans[-1][0], stop)
            else:
                spans.append((start, stop))
    return peak, spans
```

העומס קבוע בין כל שתי נקודות שינוי עוקבות. איחוד כל האירועים באותו זמן מיישם את החוזה החצי פתוח בלי לבחון מצב ביניים שאינו נמשך זמן. כשמתגלה שיא גבוה יותר מוחקים את קטעי השיא הקודם. בשוויון מוסיפים קטע, או מאריכים את הקודם אם הוא צמוד. עבור n פעילויות יש לכל היותר 2n נקודות שינוי: בניית השינויים O(n) בממוצע, המיון O(n log n) והסריקה O(n). הזיכרון O(n). למשל שתי פעילויות משקל 3 ב־[0,2) וב־[2,4) נותנות עומס 3 רציף, ולא 6 ברגע 2.

### רמזים מדורגים

- באילו זמנים בכלל יכול העומס להשתנות?
- מילון של תוספות והפחתות באותו זמן מבטל את הצורך לקבוע סדר בתוך רגע.
- שמרו רשימת קטעים של השיא הנוכחי; שיא חדש מחליף אותה.

### טעויות נפוצות

- סכימת התחלות לפני סיומים יוצרת שיא שאינו קיים בקטע זמן כלשהו.
- שמירת כל שיא ביניים מחזירה קטעים שאינם שיא סופי.
- סריקת כל דקה תלויה בטווח הזמנים ולא במספר הפעילויות.

### דרך חלופית

- אפשר לשמור רשימת אירועים ממוינת ולרכז רצפים של זמן זהה. גם שם יש לעדכן את העומס רק לאחר איחוד כל האירועים באותו זמן.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| אלגוריתם אירועים וחוזה חצי פתוח | 8 |
| כל קטעי השיא ואיחוד צמידות | 5 |
| סיבוכיות ללא סריקת הטווח | 4 |
| בדיקות וטיעון נכונות | 4 |

### בדיקות פתרון

מצב: passed

קטעי שיא ואיחוד צמידות

```python
assert peak_load([(0, 4, 2), (2, 6, 1), (6, 8, 3)]) == (3, [(2, 4), (6, 8)])
assert peak_load([(0, 2, 3), (2, 4, 3)]) == (3, [(0, 4)])
assert peak_load([(1, 5, 2), (1, 5, 2)]) == (4, [(1, 5)])
assert peak_load([]) == (0, [])
```

אורקל עצמאי בטווח קטן

```python
import random
rng = random.Random(91)
for trial in range(35):
    intervals = []
    for item in range(rng.randrange(1, 8)):
        start = rng.randrange(-3, 5)
        intervals.append((start, rng.randrange(start + 1, 8), rng.randrange(1, 5)))
    loads = [(t, sum(w for a, b, w in intervals if a <= t < b)) for t in range(-3, 8)]
    expected_peak = max(value for _, value in loads)
    expected_cells = [t for t, value in loads if value == expected_peak]
    peak, spans = peak_load(intervals)
    actual_cells = [t for a, b in spans for t in range(a, b)]
    assert peak == expected_peak and actual_cells == expected_cells
```


## שאלה 4: ספירת סדרים בלי שכנים מאותו סוג (18 נקודות)

counts הוא tuple של מספרים שלמים אי־שליליים. counts[i] מציין כמה פעולות זהות מסוג i חייבות להופיע בלוח עבודה. שתי פעולות מאותו סוג אינן יכולות להיות צמודות. פעולות מאותו סוג אינן נבדלות זו מזו.

א. כתבו count_schedules(counts) הסופרת לוחות חוקיים בלי לבנות את הלוחות עצמם. עבור counts=(2,1) יש לוח חוקי יחיד; עבור כל הספירות אפס יש לוח ריק יחיד.

ב. השתמשו ברקורסיה עם זיכרון תוצאות. הגדירו מהו מצב, מדוע צריך לזכור גם את הסוג האחרון, ומדוע ספירת כל מופע כזהות נפרדת גורמת לספירת יתר.

ג. הציגו דוגמה לתת־בעיה שניתנת לשימוש חוזר.

ד. תנו חסם למספר המצבים כפונקציה של הספירות ומספר הסוגים. התייחסו גם לעלות בניית tuple חדש.

### פתרון והסבר

המצב הוא (ספירות שנותרו, סוג אחרון). מכל מצב בוחרים סוג מותר פעם אחת, ולא מזהה של מופע.

```python
def count_schedules(counts):
    memo = {}

    def solve(remaining, last):
        key = (remaining, last)
        if key in memo:
            return memo[key]
        if sum(remaining) == 0:
            return 1
        total = 0
        for kind in range(len(remaining)):
            if kind != last and remaining[kind] > 0:
                next_counts = remaining[:kind] + (remaining[kind] - 1,) + remaining[kind + 1:]
                total += solve(next_counts, kind)
        memo[key] = total
        return total

    return solve(counts, -1)
```

בסיס הרקורסיה מחזיר 1 מפני שהמשך ריק הוא השלמה חוקית אחת. מצב עם ספירה חיובית אך ללא סוג מותר מחזיר 0. שני קידומות שונות שמותירות אותן ספירות ואותו סוג אחרון חולקות את מספר ההמשכים; לכן מפתח הזיכרון מספיק. לדוגמה, מתוך counts=(2,1,1), הקידומות (0,1,2) ו־(1,0,2) משאירות remaining=(1,0,0) ו־last=2, ולכן חולקות אותה תת־בעיה. אם יש k סוגים ו־P הוא מכפלת (counts[i]+1), קיימים לכל היותר (k+1)P מצבים. בכל מצב נבחנות עד k בחירות, ובניית tuple עולה O(k); חסם גס הוא O(k²(k+1)P) זמן ו־O(k(k+1)P) אחסון מפתחות. עומק הקריאות אינו עולה על סכום הספירות. אלו חסמים, לא טענה שכל המצבים נגישים.

### רמזים מדורגים

- מה צריך לדעת על הקידומת כדי להחליט איזה סוג מותר לבחור עכשיו?
- מופעים זהים מאותו סוג מובילים לאותו מצב הבא, ולכן אין לבחור ביניהם בנפרד.
- השתמשו ב־tuple ספירות ובסוג האחרון כמפתח מילון.

### טעויות נפוצות

- זיכרון לפי הספירות בלבד מערבב מצבים עם איסורים שונים.
- החזרת 0 עבור ההמשך הריק מבטלת כל לוח שהושלם.
- מכפלה במספר המופעים שנותרו סופרת מופעים זהים כמובחנים.

### דרך חלופית

- אפשר לבנות טבלת תכנות דינמי לפי מספר הפעולות שנותרו. גרסת הרקורסיה מגיעה רק למצבים שנדרשים בפועל.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| מצב ובסיס הרקורסיה | 5 |
| מניעת ספירת יתר וזיכרון תוצאות | 5 |
| מקרי קצה ואורקל קטן | 4 |
| חסמי מצבים ועלות | 4 |

### בדיקות פתרון

מצב: passed

ספירות קטנות ופינות

```python
assert count_schedules((2, 1)) == 1
assert count_schedules((1, 1, 1)) == 6
assert count_schedules((3, 1)) == 0
assert count_schedules((0, 0)) == 1
assert count_schedules(()) == 1
assert count_schedules((2, 2)) == 2
```

השוואה למנייה עצמאית

```python
from itertools import permutations
for counts in [(2, 1, 1), (2, 2, 1), (0, 2, 1)]:
    symbols = []
    for kind, count in enumerate(counts):
        symbols.extend([kind] * count)
    unique = set(permutations(symbols))
    expected = sum(all(order[i] != order[i - 1] for i in range(1, len(order))) for order in unique)
    assert count_schedules(counts) == expected
```


## שאלה 5: הגדרות זמניות שמסתיימות גם בזמן חריגה (15 נקודות)

ממשו מנהל הקשר TemporaryOverride(mapping, updates). עם הכניסה ל־with הוא מחיל את updates על המילון ומחזיר את mapping. ביציאה הוא משחזר את הערכים הקודמים של המפתחות שב־updates, ומוחק מפתחות מתוכם שלא היו קיימים לפני הכניסה. שינויים במפתחות אחרים שבוצעו בגוף with נשמרים.

א. השחזור חייב לפעול גם אם הגוף מעלה חריגה, והחריגה חייבת להמשיך החוצה.

ב. תמכו במנהלי הקשר שונים המקוננים זה בזה על אותו מילון. אין חובה לתמוך בכניסה חוזרת לאותו מופע בעודו פעיל; יש לדחות אותה ב־RuntimeError.

ג. אחרי יציאה מותר להשתמש שוב במופע. updates תועתק בזמן הבנייה.

ד. הסבירו מדוע None אינו סמן מספיק למפתח שלא היה קיים. החוזה משחזר הפניות לערכים קודמים, ואינו מבצע העתקה עמוקה של תוכנם.

### פתרון והסבר

יש לשמור מצב עבור מפתחות updates בלבד, להשתמש בסמן ייחודי לחוסר, ולהחזיר False מ־__exit__.

```python
class TemporaryOverride:
    def __init__(self, mapping, updates):
        self.mapping = mapping
        self.updates = dict(updates)
        self.active = False
        self.missing = object()

    def __enter__(self):
        if self.active:
            raise RuntimeError("already active")
        self.before = {}
        for key in self.updates:
            self.before[key] = self.mapping.get(key, self.missing)
        self.mapping.update(self.updates)
        self.active = True
        return self.mapping

    def __exit__(self, error_type, error, traceback):
        for key, previous in self.before.items():
            if previous is self.missing:
                self.mapping.pop(key, None)
            else:
                self.mapping[key] = previous
        self.active = False
        return False
```

__enter__ מצלם את המצב הסמוך לכניסה, ולכן מנהל פנימי מצלם את הערכים הזמניים של החיצוני ומחזיר אותם ביציאתו. הסמן object מובחן מכל ערך חוקי, כולל None. __exit__ משחזר גם מפתח שהגוף מחק ומסיר מפתח חדש גם אם הגוף החליף את ערכו. החזרת False מאפשרת לחריגה המקורית להמשיך. מפתח שאינו ב־updates אינו מצולם ולכן שינוייו נשמרים. זוהי עסקת שינוי מצומצמת למפתחות שנבחרו, ולא גלגול לאחור של כל שינוי בכל אובייקט נגיש.

### רמזים מדורגים

- יש הבדל בין ערך None לבין מפתח שאינו קיים.
- שמרו צילום בזמן הכניסה, לא רק בזמן בניית האובייקט.
- בדקו מה אומר הערך המוחזר מ־__exit__ על חריגה בגוף.

### טעויות נפוצות

- החזרת True בולעת חריגה שהקורא צריך לדעת עליה.
- שחזור כל המילון מוחק שינויים במפתחות שלא נבחרו.
- צילום עמוק אינו נדרש ואינו שקול לשחזור הפניות לערכים.

### דרך חלופית

- אפשר לממש מנהל הקשר באמצעות contextmanager, אך המימוש כאן דורש במפורש להבין את __enter__ ואת __exit__.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| חוזה מנהל הקשר ושחזור | 5 |
| חריגות וקינון | 5 |
| סמן חוסר והעתקה | 3 |
| בדיקות מצב | 2 |

### בדיקות פתרון

מצב: passed

קינון וחריגה

```python
settings = {"mode": "normal", "empty": None}
outer = TemporaryOverride(settings, {"mode": "test", "new": 1})
try:
    with outer as current:
        assert current is settings
        with TemporaryOverride(settings, {"mode": "inner", "empty": 2}):
            assert settings["mode"] == "inner"
        assert settings["mode"] == "test" and settings["empty"] is None
        settings["other"] = 7
        del settings["mode"]
        raise ValueError("visible")
except ValueError as error:
    assert str(error) == "visible"
else:
    raise AssertionError("exception swallowed")
assert settings == {"mode": "normal", "empty": None, "other": 7}
with outer:
    assert settings["mode"] == "test"
assert settings["mode"] == "normal"
```

עדכונים עצמאיים וכניסה חוזרת

```python
updates = {"x": 2}
mapping = {"x": 1}
manager = TemporaryOverride(mapping, updates)
updates["x"] = 9
with manager:
    assert mapping["x"] == 2
    try:
        manager.__enter__()
    except RuntimeError:
        pass
    else:
        raise AssertionError("active manager reentered")
assert mapping == {"x": 1}
```


## שאלה 6: תכנון בנייה לפי תלויות וזיהוי מעגל (18 נקודות)

deps הוא מילון: כל מפתח הוא שם רכיב וכל ערך הוא רשימת רכיבים שחייבים להיבנות לפניו. targets היא רשימת הרכיבים המבוקשים. סדר התלויות ברשימות הוא סדר הביקור הנדרש.

א. כתבו build_order(deps, targets) המחזירה סדר בנייה של הרכיבים הנחוצים בלבד. כל רכיב יופיע פעם אחת וכל תלות תופיע לפני התלוי בה.

ב. אם רכיב נגיש אינו קיים כמפתח, העלו ValueError עם ההודעה unknown: NAME. אם קיים מעגל נגיש, העלו ValueError עם מסלול המעגל, למשל cycle: A -> B -> A.

ג. רכיב פגום שאינו נגיש מהיעדים אינו רלוונטי לבקשה ואינו אמור להכשיל אותה.

ד. הסבירו מדוע visited בוליאני אינו מספיק להבחין בין שיתוף תלות חוקי לבין מעגל. נתחו זמן וזיכרון ביחס לתת־הגרף הנגיש.

### פתרון והסבר

משתמשים בשלושה מצבים: טרם בוקר, נמצא במסלול הפעיל, והושלם. רכיב נוסף לפלט רק אחרי השלמת תלויותיו.

```python
def build_order(deps, targets):
    state = {}
    path = []
    order = []

    def visit(name):
        if name not in deps:
            raise ValueError("unknown: " + name)
        if state.get(name, 0) == 1:
            start = path.index(name)
            raise ValueError("cycle: " + " -> ".join(path[start:] + [name]))
        if state.get(name, 0) == 0:
            state[name] = 1
            path.append(name)
            for requirement in deps[name]:
                visit(requirement)
            path.pop()
            state[name] = 2
            order.append(name)

    for target in targets:
        visit(target)
    return order
```

פגישה חוזרת ברכיב שהושלם היא שיתוף חוקי ואינה מחייבת בנייה נוספת. פגישה ברכיב שעדיין במסלול הפעיל יוצרת מעגל, שאפשר להציג מחיתוך path. החיפוש מתחיל ביעדים בלבד ולכן מתעלם מחלקים לא נגישים. בסיום ביקור תקין כל תלות כבר הוכנסה לפלט, ולכן הוספת הרכיב משמרת את תנאי הסדר. בהנחת מילון בזמן ממוצע קבוע, חיפוש תקין עולה O(V+E), עם O(V) מצב, פלט ומחסנית. יצירת הודעת מעגל מוסיפה עבודה באורך המסלול שבו התגלה הכשל.

### רמזים מדורגים

- מה ההבדל בין רכיב שכבר הסתיים לבין רכיב שעדיין מחכה לתלות שלו?
- הכניסו רכיב לפלט בעת חזרה מהביקור, לא בתחילת הכניסה.
- מחסנית המסלול הפעיל מאפשרת להציג את המעגל ולא רק לדווח שקיים אחד.

### טעויות נפוצות

- קבוצה יחידה של visited עלולה להסתיר מעגל או לדווח מעגל בשיתוף תלות חוקי.
- סריקת כל המילון מכשילה בקשה בגלל רכיב לא נחוץ.
- הוספה לפני התלויות מחזירה סדר הפוך לחוזה.

### דרך חלופית

- אפשר להשתמש באלגוריתם המבוסס על דרגות כניסה לאחר איסוף תת־הגרף הנגיש; הצגת מסלול מעגל ספציפי תדרוש ניתוח נוסף.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| שלושה מצבים וסדר תקין | 6 |
| שגיאות ומסלול מעגל | 4 |
| תחום נגישות ושיתוף תלויות | 4 |
| סיבוכיות ובדיקות | 4 |

### בדיקות פתרון

מצב: passed

תלות משותפת ורכיב לא נגיש

```python
deps = {"app": ["ui", "engine"], "ui": ["base"], "engine": ["base"], "base": [], "unused": ["missing"]}
assert build_order(deps, ["app", "ui"]) == ["base", "ui", "engine", "app"]
assert build_order(deps, []) == []
```

מעגל ורכיב חסר

```python
for graph, targets, expected in [({"A": ["B"], "B": ["A"]}, ["A"], "cycle: A -> B -> A"), ({"A": ["X"]}, ["A"], "unknown: X"), ({"A": ["A"]}, ["A"], "cycle: A -> A")]:
    try:
        build_order(graph, targets)
    except ValueError as error:
        assert str(error) == expected
    else:
        raise AssertionError("invalid dependency accepted")
```


## הערות בקרת איכות

- דרגות הקושי וזמני הפתרון הם הערכות הוראה ויש להתאים אותם לכיתה

</div>
