<div dir="rtl">

# מבחן Python: תכנון, רקורסיה וניהול נתונים

גרסה A · 150 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: בדיקת סימטריה באמצעות גבולות (19 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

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
| הפלט המדויק וסדר השורות | 7 |
| מעקב נכון אחר מצב המשתנים | 6 |
| הסבר זרימת הבקרה | 4 |
| דיוק ברווחים ובסוגי הערכים | 2 |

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


## שאלה 2: רצף התראות ממושך (19 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו longest_alert(readings, threshold) המחזירה את אורך הרצף הרציף הארוך ביותר של ערכים שלפחות threshold. רשימה ריקה מחזירה 0. אין לשנות את הרשימה או להשתמש ב־max. חשבו result עבור readings=[8, 7, 12, 8, 7, 11, 7, 7], threshold=9, והדפיסו אותו.

### פתרון והסבר

1


```python
def longest_alert(readings, threshold):
    longest = 0
    current = 0
    for value in readings:
        if value >= threshold:
            current = current + 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest

readings = [8, 7, 12, 8, 7, 11, 7, 7]
result = longest_alert(readings, 9)
print(result)
```

current מתאר רק את הרצף שמסתיים במיקום הנוכחי. longest שומר את השיא בכל הקידומת שכבר נסרקה.

### רמזים מדורגים

- נדרשים שני מונים בעלי תפקידים שונים.
- ערך נמוך מהסף מאפס רק את הרצף הנוכחי.
- עדכנו את השיא בזמן הארכת רצף.

### טעויות נפוצות

- עדכון השיא רק לאחר סיום רצף מפספס רצף שמגיע לסוף.
- ספירת כל הערכים המתאימים בלי דרישת רציפות.

### דרך חלופית

- אפשר לשמור את אינדקס הערך האחרון שהיה מתחת לסף. לכל ערך מתאים, ההפרש בין האינדקס הנוכחי לבין אותו אינדקס נותן את אורך הרצף הנוכחי, וממנו מעדכנים שיא.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 4 |
| פתרון נכון ונימוק השיטה | 9 |
| טיפול במקרי קצה ובדיקות | 4 |
| בהירות ושמות משתנים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 1
assert readings == [8, 7, 12, 8, 7, 11, 7, 7]
```

edge_cases

```python
assert longest_alert([], 4) == 0
assert longest_alert([4, 4, 4], 4) == 3
assert longest_alert([2, 3], 4) == 0
assert longest_alert([4, 1, 4, 4], 4) == 2
```


## שאלה 3: תחום מותר כעצם (16 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

ממשו AllowedRange(low, high), כאשר low<=high. המתודה clamp(value) מחזירה low אם הערך קטן מהתחום, high אם הוא גדול ממנו, ואת הערך עצמו אחרת. המתודה אינה משנה את הגבולות. צרו תחום [18,26], חשבו result עבור 16 והדפיסו אותו.

### פתרון והסבר

18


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

allowed = AllowedRange(18, 26)
result = allowed.clamp(16)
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
| הבנת הדרישות והקלט | 3 |
| פתרון נכון ונימוק השיטה | 8 |
| טיפול במקרי קצה ובדיקות | 3 |
| בהירות ושמות משתנים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 18
assert allowed.low == 18
assert allowed.high == 26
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


## שאלה 4: המרה עם ברירת מחדל (16 נקודות)

בתוכנית שלפניכם יש תקלה. מצאו אותה, הסבירו כיצד היא משפיעה ותקנו את הקוד כך שיקיים את הדרישות.

כתבו read_nonnegative(text, fallback). text היא מחרוזת. אם int(text) מצליחה והתוצאה אינה שלילית, החזירו אותה; אחרת החזירו fallback, מספר שלם לא שלילי. טפלו ב־ValueError במפורש. הדפיסו result עבור text='3.5', fallback=36.

```python
def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value <= 0:
        return fallback
    return value

result = read_nonnegative('3.5', 36)
print(result)
```

### פתרון והסבר

36


```python
def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value < 0:
        return fallback
    return value

result = read_nonnegative('3.5', 36)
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
| בדיקה שהכשל לא חוזר | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 36
```

edges

```python
assert read_nonnegative('0', 9) == 0
assert read_nonnegative('-1', 9) == 9
assert read_nonnegative('4.5', 9) == 9
assert read_nonnegative(' 7 ', 9) == 7
assert read_nonnegative('', 9) == 9
```


## שאלה 5: סכימת קובץ טקסט בזיכרון (15 נקודות)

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

stream = io.StringIO('4\n\n 11 \n14\n')
result = sum_stream(stream)
print(result)
```

### פתרון והסבר

29


```python
import io

def sum_stream(stream):
    total = 0
    for line in stream:
        cleaned = line.strip()
        if cleaned != "":
            total = total + int(cleaned)
    return total

stream = io.StringIO('4\n\n 11 \n14\n')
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
| הפלט המדויק וסדר השורות | 6 |
| מעקב נכון אחר מצב המשתנים | 5 |
| הסבר זרימת הבקרה | 3 |
| דיוק ברווחים ובסוגי הערכים | 1 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 29
assert stream.closed is False
```

empty_and_negative

```python
assert sum_stream(io.StringIO('')) == 0
assert sum_stream(io.StringIO(' ' + chr(10) + chr(9))) == 0
assert sum_stream(io.StringIO('-2' + chr(10) + '3')) == 1
```


## שאלה 6: איחוד כמויות בלי שינוי המקור (15 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו combine_stock(current, incoming) שמחזירה מילון חדש המכיל את כל המוצרים וסכום הכמויות עבור מוצר המופיע בשני המילונים. אין לשנות אף קלט. כל הכמויות שלמות ולא שליליות. current={'pens': 5, 'pads': 2}, incoming={'pens': 4, 'clips': 8}. שמרו result והדפיסו אותו.

### פתרון והסבר

{'pens': 9, 'pads': 2, 'clips': 8}


```python
def combine_stock(current, incoming):
    result = current.copy()
    for product in incoming:
        if product in result:
            result[product] = result[product] + incoming[product]
        else:
            result[product] = incoming[product]
    return result

current = {'pens': 5, 'pads': 2}
incoming = {'pens': 4, 'clips': 8}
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
| הבנת הדרישות והקלט | 3 |
| פתרון נכון ונימוק השיטה | 8 |
| טיפול במקרי קצה ובדיקות | 3 |
| בהירות ושמות משתנים | 1 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == {'pens': 9, 'pads': 2, 'clips': 8}
assert current == {'pens': 5, 'pads': 2}
assert incoming == {'pens': 4, 'clips': 8}
assert result is not current
```

empty_and_overlap

```python
assert combine_stock({}, {}) == {}
assert combine_stock({'x': 0}, {'x': 2}) == {'x': 2}
assert combine_stock({}, {'a': 3}) == {'a': 3}
```


## הערות בקרת איכות

- גרסאות א/ב תואמות בנושא, בסוג, בקושי ובניקוד. שקילות הקושי היא הערכת מחבר, ללא כיול על ביצועי תלמידים
- דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

</div>
