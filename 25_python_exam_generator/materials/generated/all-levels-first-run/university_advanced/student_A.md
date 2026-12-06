<div dir="rtl">

# אקדמיה · Python מתקדם · מבחן תרגול

גרסה A · 120 דקות · 100 נקודות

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


## שאלה 2: איטרטור של דגימות חסומות (23 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

ממשו StepIterator(start, stop, step), עם step חיובי. __iter__ מחזירה self. __next__ מחזירה את הערך הנוכחי ומקדמת ב־step, ועוצרת ב־StopIteration כאשר current>=stop. האיטרטור חד־פעמי; אין לאפסו ב־__iter__. צרו אותו עבור 1,14,4, המירו לרשימה בשם result והדפיסו.


## שאלה 3: ספירת מסלולים קצרים ביותר בגרף (33 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

הגרף המכוון הלא־ממושקל מיוצג במילון רשימות שכנות: {'hub1': ['hub2', 'hub3'], 'hub2': ['hub4'], 'hub3': ['hub4'], 'hub4': ['hub5'], 'hub5': []}. כל צומת מופיע כמפתח, וללא קשתות כפולות. start ו־target הם מפתחות קיימים. כתבו shortest_route_count(graph,start,target) המחזירה את מספר המסלולים בעלי מספר הקשתות המזערי. ללא מסלול החזירו 0; אם start==target ספרו מסלול ריק יחיד. השתמשו ב־BFS ותור עם אינדקס ראש, בלי pop(0), בלי לשנות את הקלט. זמן O(V+E), תחת מודל פעולות מילון קבועות וחיבור מספרים בעלות יחידה. הדפיסו result עבור 'hub1' אל 'hub5'.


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


</div>
