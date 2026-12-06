<div dir="rtl">

# אקדמיה · Python מתקדם · מבחן תרגול

גרסה A · 120 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: מסלולים בצעדים של שתיים ושלוש (20 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
def count_routes(distance):
    if distance == 0:
        return 1
    if distance < 0:
        return 0
    return count_routes(distance - 2) + count_routes(distance - 3)

result = count_routes(6)
print(result)
```

### פתרון והסבר

```text
2
```

```python
def count_routes(distance):
    if distance == 0:
        return 1
    if distance < 0:
        return 0
    return count_routes(distance - 2) + count_routes(distance - 3)

result = count_routes(6)
print(result)
```

כל מסלול מתחיל ב־2 או ב־3. אלה קבוצות זרות, ולכן מחברים את מספרי המסלולים שנותרו לאחר בחירת הצעד הראשון. זו רקורסיה נאיבית עם עבודה חוזרת, לא פתרון יעיל למרחקים גדולים.

### רמזים מדורגים

- מתי המרחק הושלם בדיוק?
- מה משמעות מרחק שנותר שלילי?
- פצלו לפי הצעד הראשון, לא לפי מיקום הצעד האחרון ברשימה.

### טעויות נפוצות

- החזרת 0 עבור distance=0 מוחקת את כל המסלולים התקפים.
- הנחה שהרקורסיה ליניארית למרות שני ענפים.

### דרך חלופית

- אם נלמדו רשימות ולולאות, אפשר לחשב טבלת תוצאות מהמרחק 0 כלפי מעלה וכך להימנע מעבודה חוזרת.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 8 |
| מעקב נכון אחר מצב המשתנים | 6 |
| הסבר זרימת הבקרה | 4 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 2
```

bases

```python
assert count_routes(0) == 1
assert count_routes(-1) == 0
assert count_routes(1) == 0
assert count_routes(2) == 1
assert count_routes(5) == 2
assert count_routes(6) == 2
```


## שאלה 2: איטרטור של דגימות חסומות (23 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

ממשו StepIterator(start, stop, step), עם step חיובי. __iter__ מחזירה self. __next__ מחזירה את הערך הנוכחי ומקדמת ב־step, ועוצרת ב־StopIteration כאשר current>=stop. האיטרטור חד־פעמי; אין לאפסו ב־__iter__. צרו אותו עבור 1,14,4, המירו לרשימה בשם result והדפיסו.

### פתרון והסבר

[1, 5, 9, 13]


```python
class StepIterator:
    def __init__(self, start, stop, step):
        self.current = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.stop:
            raise StopIteration
        value = self.current
        self.current = self.current + self.step
        return value

iterator = StepIterator(1, 14, 4)
result = list(iterator)
print(result)
```

__next__ שומרת את הערך להחזרה לפני ההתקדמות. לאחר מיצוי, כל קריאה נוספת ממשיכה להעלות StopIteration.

### רמזים מדורגים

- חוזה האיטרטור מחייב להחזיר ערך אחד בכל next.
- הבדיקה מתבצעת לפני ההחזרה.
- איטרטור ואוסף שניתן לאיטרציה מחדש אינם אותו חוזה.

### טעויות נפוצות

- איפוס current בכל __iter__ משבש חד־פעמיות.
- החזרת None במקום העלאת StopIteration.

### דרך חלופית

- להשוואה בלבד, אם נלמדו פונקציות יוצרות ו־yield, אפשר לממש את אותו רצף ב־generator. הוא חוסך מתודות מצב מפורשות, אך אינו ממלא את דרישת השאלה לממש StepIterator. עדיין יש לשמור על עצירה לפני stop ועל חד־פעמיות.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 5 |
| פתרון נכון ונימוק השיטה | 11 |
| טיפול במקרי קצה ובדיקות | 5 |
| בהירות ושמות משתנים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == [1, 5, 9, 13]
assert list(iterator) == []
```

empty_and_boundary

```python
assert list(StepIterator(4, 4, 2)) == []
assert list(StepIterator(1, 2, 3)) == [1]
assert list(StepIterator(0, 5, 2)) == [0, 2, 4]
```


## שאלה 3: ספירת מסלולים קצרים ביותר בגרף (33 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

הגרף המכוון הלא־ממושקל מיוצג במילון רשימות שכנות: {'hub1': ['hub2', 'hub3'], 'hub2': ['hub4'], 'hub3': ['hub4'], 'hub4': ['hub5'], 'hub5': []}. כל צומת מופיע כמפתח, וללא קשתות כפולות. start ו־target הם מפתחות קיימים. כתבו shortest_route_count(graph,start,target) המחזירה את מספר המסלולים בעלי מספר הקשתות המזערי. ללא מסלול החזירו 0; אם start==target ספרו מסלול ריק יחיד. השתמשו ב־BFS ותור עם אינדקס ראש, בלי pop(0), בלי לשנות את הקלט. זמן O(V+E), תחת מודל פעולות מילון קבועות וחיבור מספרים בעלות יחידה. הדפיסו result עבור 'hub1' אל 'hub5'.

### פתרון והסבר

2


```python
def shortest_route_count(graph, start, target):
    distance = {start: 0}
    ways = {start: 1}
    queue = [start]
    head = 0
    while head < len(queue):
        current = queue[head]
        head = head + 1
        for neighbor in graph[current]:
            next_distance = distance[current] + 1
            if neighbor not in distance:
                distance[neighbor] = next_distance
                ways[neighbor] = ways[current]
                queue.append(neighbor)
            elif distance[neighbor] == next_distance:
                ways[neighbor] = ways[neighbor] + ways[current]
    if target not in ways:
        return 0
    return ways[target]

graph = {'hub1': ['hub2', 'hub3'], 'hub2': ['hub4'], 'hub3': ['hub4'], 'hub4': ['hub5'], 'hub5': []}
result = shortest_route_count(graph, 'hub1', 'hub5')
print(result)
```

BFS מעבד צמתים לפי מרחק עולה. בגילוי ראשון שומרים מרחק ומספר דרכים; כאשר מוצאים דרך נוספת באותו מרחק, מוסיפים את מספר הדרכים של הקודם. דרך ארוכה יותר אינה משפיעה. אינדקס ראש מונע הזזת איברי התור. מספר המסלולים עשוי להיות גדול, ולכן עלות הביטים של חיבורים אינה כלולה בניתוח יחידת־העלות.

### רמזים מדורגים

- מרחק לבדו אינו מספיק; נדרש גם מונה דרכים לכל צומת.
- הבחינו בין גילוי ראשון לבין מסלול נוסף באותו אורך.
- אל תוסיפו שוב לתור צומת שכבר התגלה.

### טעויות נפוצות

- ספירת כל מסלול, גם אם הוא ארוך מהמזערי.
- איפוס ways כאשר מתגלה מסלול נוסף קצר באותה מידה.
- שימוש בתור עם pop(0) פוגע בחסם הזמן.

### דרך חלופית

- אפשר לבצע שני שלבים: BFS לחישוב מרחקים בלבד, ואז לספור דרכים בסדר שכבות בעזרת קשתות שמעלות את המרחק בדיוק ב־1. ההפרדה מקלה להוכיח נכונות ושומרת זמן O(V+E) במודל שנקבע.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 7 |
| פתרון נכון ונימוק השיטה | 16 |
| טיפול במקרי קצה ובדיקות | 7 |
| בהירות ושמות משתנים | 3 |

### בדיקות פתרון

מצב: passed

example

```python
assert result == 2
assert graph == {'hub1': ['hub2', 'hub3'], 'hub2': ['hub4'], 'hub3': ['hub4'], 'hub4': ['hub5'], 'hub5': []}
```

graph_boundaries

```python
assert shortest_route_count({'s': []}, 's', 's') == 1
assert shortest_route_count({'s': [], 't': []}, 's', 't') == 0
assert shortest_route_count({'s': ['a', 'b'], 'a': ['t'], 'b': ['t'], 't': []}, 's', 't') == 2
assert shortest_route_count({'s': ['a'], 'a': ['s', 't'], 't': []}, 's', 't') == 1
```


## שאלה 4: תכונה מנוהלת עם אימות (24 נקודות)

קראו את התוכנית וכתבו את הפלט המדויק, כולל סדר השורות והרווחים. נמקו את שינויי המשתנים. אם תבחרו בטבלת מעקב, בנו אותה בעצמכם.

כל הנתונים והפעולות מופיעים בקוד. קלט הנדרש לתוכנית, אם ישנו, מוצג בנפרד.

```python
class Stock:
    def __init__(self, quantity):
        self.quantity = quantity

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("quantity must be nonnegative")
        self._quantity = value

stock = Stock(2)
stock.quantity = 15
print(stock.quantity)
```

### פתרון והסבר

```text
15
```

```python
class Stock:
    def __init__(self, quantity):
        self.quantity = quantity

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("quantity must be nonnegative")
        self._quantity = value

stock = Stock(2)
stock.quantity = 15
print(stock.quantity)
```

הבנאי משתמש באותה property ולכן האימות אינו משוכפל. הערך נכתב ל־_quantity כדי לא להפעיל שוב את ה־setter של quantity.

### רמזים מדורגים

- property מאפשרת גישה כמו תכונה עם לוגיקה של מתודה.
- שם האחסון הפנימי חייב להיות שונה.
- בדקו תקינות לפני שינוי המצב.

### טעויות נפוצות

- self.quantity = value בתוך ה־setter גורם לרקורסיה.
- כתיבה לפני raise משאירה מצב לא תקין לאחר החריגה.

### דרך חלופית

- אפשר לבנות property במפורש באמצעות פונקציות get_quantity ו־set_quantity וקריאה ל־property, במקום תחביר decorators. בשתי הצורות האימות נעשה לפני עדכון _quantity.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 10 |
| מעקב נכון אחר מצב המשתנים | 7 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

### בדיקות פתרון

מצב: passed

example

```python
assert stock.quantity == 15
```

rejected_update

```python
edge = Stock(0)
assert edge.quantity == 0
rejected = False
try:
    edge.quantity = -1
except ValueError:
    rejected = True
assert rejected is True
assert edge.quantity == 0
```


## הערות בקרת איכות

- דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

</div>
