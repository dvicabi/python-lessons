<div dir="rtl">

# אקדמיה · Python ליבה · מבחן תרגול

גרסה A · 120 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: תחום מותר כעצם (17 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
class AllowedRange:
    def __init__(self, low, high):
        self.low = low
        self.high = high

    def clamp(self, value):
        if value < self.low:
            return self.low
        if value > self.high:
            return self.high
        return value

allowed = AllowedRange(14, 23)
result = allowed.clamp(12)
print(result)
```

### פתרון והסבר

```text
14
```

```python
class AllowedRange:
    def __init__(self, low, high):
        self.low = low
        self.high = high

    def clamp(self, value):
        if value < self.low:
            return self.low
        if value > self.high:
            return self.high
        return value

allowed = AllowedRange(14, 23)
result = allowed.clamp(12)
print(result)
```

העצם מחזיק את הגבולות, והמתודה מחשבת תוצאה בהתאם להם. אין צורך לעדכן שום תכונה בעת הבדיקה.

### רמזים מדורגים

- שמרו את הגבולות בבנאי.
- טפלו בשני צדי התחום בנפרד.
- שוויון לגבול הוא ערך תקף בתוך התחום.

### טעויות נפוצות

- שינוי low או high כדי להתאים לערך.
- שימוש בשם low בלי self בתוך מתודה.

### דרך חלופית

- אפשר לאתחל result=value, לעדכן אותו ל־low או ל־high לפי הצורך, ולהחזיר פעם אחת בסוף. אין צורך לשנות שום תכונה של העצם.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 7 |
| מעקב נכון אחר מצב המשתנים | 5 |
| הסבר זרימת הבקרה | 3 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 14
assert allowed.low == 14
assert allowed.high == 23
```

boundaries

```python
r = AllowedRange(2, 5)
assert r.clamp(2) == 2
assert r.clamp(5) == 5
assert r.clamp(3) == 3
assert r.clamp(9) == 5
assert AllowedRange(4, 4).clamp(0) == 4
```


## שאלה 2: בדיקת סימטריה באמצעות גבולות (21 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו is_mirror(text, left, right) הבודקת רקורסיבית אם המקטע הסגור [left,right] סימטרי. כאשר left>=right התוצאה True. אין ליצור חיתוכים, ואין להשתמש בלולאות. הנתונים הם text='abcda'; בדקו את כל המחרוזת ושמרו והדפיסו result. הטקסט מורכב מתווים פשוטים, והבדיקה רגישה לאותיות.

### פתרון והסבר

False


```python
def is_mirror(text, left, right):
    if left >= right:
        return True
    if text[left] != text[right]:
        return False
    return is_mirror(text, left + 1, right - 1)

text = 'abcda'
result = is_mirror(text, 0, len(text) - 1)
print(result)
```

בכל קריאה בודקים את שני הקצוות ומצמצמים את התחום. תנאי הבסיס מופיע לפני הגישה לאינדקסים, ולכן גם טקסט ריק מטופל. הזמן O(n), ומחסנית הקריאות O(n).

### רמזים מדורגים

- טווח ריק או תו יחיד כבר סימטריים.
- אי־התאמה בקצוות מאפשרת תשובה מיידית.
- הזיזו את שני הגבולות פנימה.

### טעויות נפוצות

- בדיקת text[left] לפני תנאי הבסיס נכשלת בריק.
- חיתוכים בכל קריאה מוסיפים הקצאות שאינן נדרשות.

### דרך חלופית

- אם נלמדו לולאות, אפשר להחזיק שני אינדקסים ולעדכנם בתוך while עד שהם נפגשים או עד שנמצא הבדל. הזמן נשאר ליניארי והזיכרון הנוסף קבוע, אך זו אינה תשובה לדרישת הרקורסיה המקורית.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 4 |
| פתרון נכון ונימוק השיטה | 11 |
| טיפול במקרי קצה ובדיקות | 4 |
| בהירות ושמות משתנים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result is False
```

boundaries

```python
assert is_mirror('', 0, -1) is True
assert is_mirror('x', 0, 0) is True
assert is_mirror('ab', 0, 1) is False
assert is_mirror('xabax', 1, 3) is True
```


## שאלה 3: איחוד כמויות בלי שינוי המקור (17 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
def combine_stock(current, incoming):
    result = current.copy()
    for product in incoming:
        if product in result:
            result[product] = result[product] + incoming[product]
        else:
            result[product] = incoming[product]
    return result

current = {'pens': 6, 'pads': 4}
incoming = {'pens': 2, 'clips': 6}
result = combine_stock(current, incoming)
print(result)
```

### פתרון והסבר

```text
{'pens': 8, 'pads': 4, 'clips': 6}
```

```python
def combine_stock(current, incoming):
    result = current.copy()
    for product in incoming:
        if product in result:
            result[product] = result[product] + incoming[product]
        else:
            result[product] = incoming[product]
    return result

current = {'pens': 6, 'pads': 4}
incoming = {'pens': 2, 'clips': 6}
result = combine_stock(current, incoming)
print(result)
```

העתקה מפרידה את מילון התוצאה מהמקור. מוצר קיים מצריך חיבור, ומוצר חדש מצריך הכנסה. הערכים מספריים, ולכן העתקה רדודה מספיקה כאן.

### רמזים מדורגים

- אל תתחילו ב־result = current.
- בדקו אם המפתח כבר קיים.
- בדקו גם שני מילונים ריקים.

### טעויות נפוצות

- update דורסת כמויות במקום לחבר.
- שינוי מילון המקור כאשר החוזה מבטיח תוצאה חדשה.

### דרך חלופית

- אפשר לבנות מילון ריק, להעתיק אליו את current בסריקה ראשונה, ואז לצבור incoming בסריקה שנייה. כך התהליך מפורש גם ללא copy.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 7 |
| מעקב נכון אחר מצב המשתנים | 5 |
| הסבר זרימת הבקרה | 3 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == {'pens': 8, 'pads': 4, 'clips': 6}
assert current == {'pens': 6, 'pads': 4}
assert incoming == {'pens': 2, 'clips': 6}
assert result is not current
```

empty_and_overlap

```python
assert combine_stock({}, {}) == {}
assert combine_stock({'x': 0}, {'x': 2}) == {'x': 2}
assert combine_stock({}, {'a': 3}) == {'a': 3}
```


## שאלה 4: המרה עם ברירת מחדל (17 נקודות)

בתוכנית שלפניכם יש תקלה. מצאו אותה, הסבירו כיצד היא משפיעה ותקנו את הקוד כך שיקיים את הדרישות.

כתבו read_nonnegative(text, fallback). text היא מחרוזת. אם int(text) מצליחה והתוצאה אינה שלילית, החזירו אותה; אחרת החזירו fallback, מספר שלם לא שלילי. טפלו ב־ValueError במפורש. הדפיסו result עבור text='3.5', fallback=22.

```python
def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value <= 0:
        return fallback
    return value

result = read_nonnegative('3.5', 22)
print(result)
```

### פתרון והסבר

22


```python
def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value < 0:
        return fallback
    return value

result = read_nonnegative('3.5', 22)
print(result)
```

התנאי <=0 דוחה גם אפס, אף שהחוזה מתיר אותו.

ההמרה והבדיקה העסקית נפרדות: חריגה מתארת טקסט שאינו מספר שלם, ושליליות היא ערך תקין תחבירית שאינו מותר בחוזה.

### רמזים מדורגים

- שימו בתוך try רק את ההמרה שעלולה להיכשל.
- האם מספר שלילי יוצר חריגה ב־int?
- אפס אינו שלילי.

### טעויות נפוצות

- except ללא סוג חריגה מסתיר תקלות אחרות.
- המרת 3.5 דרך float משנה את החוזה שדורש int(text).

### דרך חלופית

- אפשר לשים את בדיקת value<0 בענף else של try/except. ענף else רץ רק אם ההמרה הצליחה, ומפריד בין כשל ההמרה לבין בדיקת התחום.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| איתור מקור השגיאה | 3 |
| הסבר הכשל ודוגמה הממחישה אותו | 4 |
| תיקון תקין השומר על החוזה | 7 |
| בדיקה שהכשל לא חוזר | 3 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 22
```

edges

```python
assert read_nonnegative('0', 9) == 0
assert read_nonnegative('-1', 9) == 9
assert read_nonnegative('4.5', 9) == 9
assert read_nonnegative(' 7 ', 9) == 7
assert read_nonnegative('', 9) == 9
```


## שאלה 5: הדפסה לעומת ערך מוחזר (11 נקודות)

מהו הפלט המלא של התוכנית? בחרו תשובה אחת והסבירו מהו הערך של result.

```python
def announce(number):
    print(number + 3)

result = announce(3)
print(result)
```

1. 6
6
2. 6
None
3. 6
4. None
6

### פתרון והסבר

6
None

תשובה נכונה: 2

```python
def announce(number):
    print(number + 3)

result = announce(3)
print(result)
```

announce מדפיסה את הסכום, אך אין בה return עם ערך. לכן הקריאה מחזירה None, שנשמר ב־result ומודפס בשורה השנייה.

### רמזים מדורגים

- עקבו בנפרד אחרי מה שמופיע על המסך ואחרי מה שחוזר לקורא.
- האם יש return בגוף הפונקציה?
- print עצמה אינה קובעת את ערך החזרה של announce.

### טעויות נפוצות

- הנחה שמה שהודפס הוא בהכרח ערך החזרה.
- התעלמות מהדפסה שמתרחשת בתוך הפונקציה.

### דרך חלופית

- אפשר לבנות שני טורים נפרדים: טור 'פלט למסך' וטור 'ערך מוחזר'. מילוי הטורים לכל קריאה מונע את הערבוב בין print לבין return.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| בחירת התשובה הנכונה | 4 |
| הנמקה התואמת את התנהגות הקוד | 6 |
| בהירות ההסבר | 1 |

### בדיקות פתרון

מצב: passed

return_value

```python
assert result is None
```


## שאלה 6: סכימת קובץ טקסט בזיכרון (17 נקודות)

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

stream = io.StringIO('2\n\n 6 \n9\n')
result = sum_stream(stream)
print(result)
```

### פתרון והסבר

```text
17
```

```python
import io

def sum_stream(stream):
    total = 0
    for line in stream:
        cleaned = line.strip()
        if cleaned != "":
            total = total + int(cleaned)
    return total

stream = io.StringIO('2\n\n 6 \n9\n')
result = sum_stream(stream)
print(result)
```

StringIO מממש ממשק קריאה דומה לקובץ בלי תלות בדיסק. strip מסירה רווחים וירידת שורה לפני בדיקת הריק וההמרה.

### רמזים מדורגים

- כל איטרציה מחזירה שורה כולל אפשרות לירידת שורה.
- בדקו ריק לפני int.
- מי שיצר את המשאב אחראי על מחזור חייו.

### טעויות נפוצות

- int על שורה ריקה מעלה ValueError.
- סגירת משאב של הקורא בלי שהחוזה מתיר זאת.

### דרך חלופית

- אפשר לקרוא את כל הטקסט, לפצל לשורות באמצעות splitlines ולסכום לאחר ניקוי. הדבר פשוט לקובץ קטן, אך דורש זיכרון לכל התוכן במקום מעבר שורה־שורה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 7 |
| מעקב נכון אחר מצב המשתנים | 5 |
| הסבר זרימת הבקרה | 3 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 17
assert stream.closed is False
```

empty_and_negative

```python
assert sum_stream(io.StringIO('')) == 0
assert sum_stream(io.StringIO(' ' + chr(10) + chr(9))) == 0
assert sum_stream(io.StringIO('-2' + chr(10) + '3')) == 1
```


## הערות בקרת איכות

- דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

</div>
