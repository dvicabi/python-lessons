<div dir="rtl">

# תיכון · מחלקות וירושה · מבחן חשיבה ויישום

גרסה A · 120 דקות · 100 נקודות

**עותק מורה: כולל פתרונות. יש לבדוק התאמה לכיתה לפני חלוקה.**

קראו את כל ההוראות. יש להסביר בחירות ולבדוק מקרי קצה כאשר השאלה דורשת זאת.
אין להשתמש בכלים הבאים: break, continue, טאפלים ופירוק ערכים, מילונים, קבוצות, בניית אוספים מקוצרת, פונקציות lambda, global, nonlocal, ייבוא ספריות, with, דקורטורים, פרמטרים מתקדמים (*args, **kwargs).
עומק קינון לולאות מרבי: 3.
בשאלות מעקב בנו טבלת מעקב בעצמכם וכתבו פלט מדויק.

## שאלה 1: שני שמות לאותו מד וחיישן נוסף (11 נקודות)

א. בנו טבלת מעקב של האובייקטים עצמם, לא רק של שמות המשתנים, וכתבו את הפלט.

ב. הסבירו מדוע שינוי דרך meters[1] משפיע על meters[0] אך לא על meters[2].

ג. כיצד יש לשנות רק את יצירת הרשימה כדי ששני האיברים הראשונים יהיו מדים עצמאיים עם אותו מצב התחלתי?

```python
class Meter:
    def __init__(self, value):
        self.value = value
    def consume(self, amount):
        if amount <= self.value:
            self.value = self.value - amount
            return True
        return False
first = Meter(9)
second = Meter(9)
meters = [first, first, second]
print(meters[1].consume(4))
print(meters[0].consume(6))
print(meters[0].value, meters[1].value, meters[2].value)
```

### פתרון והסבר

```text
True
False
5 5 9
```

```python
class Meter:
    def __init__(self, value):
        self.value = value
    def consume(self, amount):
        if amount <= self.value:
            self.value = self.value - amount
            return True
        return False
first = Meter(9)
second = Meter(9)
meters = [first, first, second]
print(meters[1].consume(4))
print(meters[0].consume(6))
print(meters[0].value, meters[1].value, meters[2].value)
```

שני המקומות הראשונים ברשימה מפנים ל־first. הקריאה דרך מקום 1 מפחיתה את ערכו מ־9 ל־5 ומחזירה True. הקריאה דרך מקום 0 מבקשת 6 כשהיתרה 5, ולכן מחזירה False ללא שינוי. second עדיין מכיל 9. כדי ליצור עצמאות אפשר לכתוב meters=[first,Meter(9),second]; אז צריכה באיבר השני אינה משנה את הראשון. שוויון בערכים ההתחלתיים אינו זהות של אובייקט.

### רמזים מדורגים

- ציירו אובייקט אחד עבור first ואובייקט אחר עבור second.
- שתי הופעות של first ברשימה אינן יוצרות עותק.
- בדקו את יתרת האובייקט לפני כל קריאה.

### טעויות נפוצות

- הנחה שכל מקום ברשימה מכיל אובייקט נפרד.
- הפחתת היתרה גם כאשר consume מחזירה False.

### דרך חלופית

- אפשר ליצור שלושה Meter(9) ישירות ברשימה; הקריאות יפעלו אז על שלושה מצבים עצמאיים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| מעקב אובייקטים ופלט | 5 |
| הבחנת זהות מערך | 3 |
| יצירת אובייקטים עצמאיים | 3 |

### בדיקות פתרון

מצב: passed


## שאלה 2: חלון המדידות האחרון (19 נקודות)

ממשו ReadingWindow(capacity) כאשר capacity הוא שלם חיובי. לכל אובייקט רשימת מדידות עצמאית.

א. add(value) מוסיפה מדידה שלמה; אם מספר המדידות חורג מהקיבולת, מסירים רק את הישנה ביותר.

ב. average() מחזירה ממוצע של המדידות הנוכחיות, או None אם החלון ריק.

ג. snapshot() מחזירה רשימה חדשה של המדידות, כך ששינוי שלה מבחוץ לא ישנה את האובייקט.

ד. הסבירו ובדקו קיבולת 1 ושני חלונות עצמאיים. אין להשתמש ב־sum.

### פתרון והסבר

חלון בקיבולת 3 שאליו נוספו 4,8,10,2 מחזיק [8,10,2], והממוצע שלו 20/3. snapshot מחזירה עותק של הרשימה.

```python
class ReadingWindow:
    def __init__(self, capacity):
        self.capacity = capacity
        self.values = []
    def add(self, value):
        self.values.append(value)
        if len(self.values) > self.capacity:
            self.values.pop(0)
    def average(self):
        if len(self.values) == 0:
            return None
        total = 0
        for value in self.values:
            total = total + value
        return total / len(self.values)
    def snapshot(self):
        return self.values[:]
```

הבנאי יוצר values חדשה לכל מופע. add מוסיפה בסוף; אם יש חריגה, pop(0) מוציא את המדידה הוותיקה ביותר. מאחר שכל קריאה מוסיפה מדידה אחת, נדרשת לכל היותר הסרה אחת. average בודקת ריק לפני החלוקה. snapshot מחזירה חיתוך מלא של רשימת מספרים, ולכן שינוי איבר בעותק אינו משנה את המקור. בקיבולת 1 נשארת תמיד המדידה האחרונה בלבד.

### רמזים מדורגים

- צרו את רשימת המצב בתוך __init__.
- אחרי הוספת מדידה בדקו חריגה מהקיבולת.
- החזרת self.values עצמה מאפשרת למשתמש לשנות את המצב מבחוץ.

### טעויות נפוצות

- יצירת רשימה כתכונת מחלקה המשותפת לכל החלונות.
- חלוקה באפס או החזרת הרשימה הפנימית מ־snapshot.

### דרך חלופית

- אפשר לשמור צובר ולתקן אותו בהוספה ובהסרה כדי לחשב ממוצע בלי סריקה. זה שיפור אפשרי, אך דורש לשמור על עקביות בין הצובר לרשימה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| מצב עצמאי והסרת מדידה ישנה | 7 |
| ממוצע ומקרה ריק | 6 |
| צילום מצב ובדיקות עצמאות | 6 |

### בדיקות פתרון

מצב: passed

בדיקת התוצאה ומקרי קצה

```python
window = ReadingWindow(3)
assert window.average() is None
for value in [4, 8, 10, 2]:
    window.add(value)
assert window.snapshot() == [8, 10, 2]
assert abs(window.average() - 20 / 3) < 1e-10
copy = window.snapshot()
copy[0] = 999
assert window.snapshot() == [8, 10, 2]
one = ReadingWindow(1)
one.add(-4)
one.add(6)
assert one.snapshot() == [6] and one.average() == 6.0
assert window.snapshot() == [8, 10, 2]
```


## שאלה 3: נסיעה בירושה עם תעריף אחר (18 נקודות)

RouteCard שומרת balance שאינו שלילי. ride(stops) מקבלת מספר תחנות שלם חיובי; קלט שאינו חיובי נדחה. אם היתרה מספיקה לעלות הנסיעה, מפחיתים ומחזירים True; אחרת מחזירים False בלי לשנות יתרה. cost(stops) במחלקת הבסיס עולה 2 לכל תחנה.

א. השלימו את מחלקת הבסיס.

ב. השלימו CappedCard שבה העלות לנסיעה היא לכל היותר 6, בלי להעתיק את ride.

ג. הסבירו איזו cost תופעל מתוך ride כאשר האובייקט הוא CappedCard.

```python
class RouteCard:
    def __init__(self, balance):
        self.balance = balance
    def cost(self, stops):
        return 2 * stops
    def ride(self, stops):
        ...
class CappedCard(RouteCard):
    def cost(self, stops):
        ...
```

### פתרון והסבר

כרטיס רגיל עם יתרה 8 אינו מספיק לנסיעה של 5 תחנות; CappedCard עם אותה יתרה משלם 6 ונשאר עם 2. ride משתמשת ב־self.cost ולכן נבחר מימוש מחלקת האובייקט.

```python
class RouteCard:
    def __init__(self, balance):
        self.balance = balance
    def cost(self, stops):
        return 2 * stops
    def ride(self, stops):
        if stops <= 0:
            return False
        price = self.cost(stops)
        if price > self.balance:
            return False
        self.balance = self.balance - price
        return True
class CappedCard(RouteCard):
    def cost(self, stops):
        price = super().cost(stops)
        if price > 6:
            price = 6
        return price
```

ride מרכזת את תהליך האימות והחיוב. היא קוראת ל־self.cost ולא ישירות ל־RouteCard.cost, ולכן ההחלפה במחלקת הבן נשמרת גם בתוך מתודה בירושה. CappedCard מקבלת את המחיר הרגיל דרך super ואז מגבילה אותו. תחנות לא חיוביות נבדקות לפני חישוב המחיר, ויתרה מתעדכנת רק אחרי שהנסיעה אושרה. כך שני סוגי הכרטיסים מקיימים אותו חוזה חיוב.

### רמזים מדורגים

- איזה חלק בתהליך זהה בשני הכרטיסים ואיזה חלק משתנה?
- קריאה דרך self מאפשרת למתודה המוחלפת להשתתף.
- עדכנו את היתרה רק אחרי בדיקת המחיר.

### טעויות נפוצות

- שכפול ride במחלקת הבן.
- קריאה קשיחה ל־RouteCard.cost מתוך ride וביטול החלפת התעריף.

### דרך חלופית

- אפשר לממש את תקרת המחיר ישירות במחלקת הבן בלי super, אבל אז נשכפל את נוסחת התעריף הבסיסי; כאן שימוש חוזר מתאים יותר.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| חוזה חיוב ושמירת מצב בכשל | 6 |
| החלפת cost בלי שכפול ride | 6 |
| הסבר בחירת המתודה ובדיקות | 6 |

### בדיקות פתרון

מצב: passed

בדיקת התוצאה ומקרי קצה

```python
regular = RouteCard(8)
capped = CappedCard(8)
assert regular.ride(5) is False and regular.balance == 8
assert capped.ride(5) is True and capped.balance == 2
assert capped.ride(1) is True and capped.balance == 0
assert capped.ride(1) is False and capped.balance == 0
assert regular.ride(0) is False and regular.balance == 8
assert regular.ride(-2) is False and regular.balance == 8
assert regular.ride(4) is True and regular.balance == 0
```


## שאלה 4: יומן אחד שמופיע בטעות אצל כולם (13 נקודות)

כל Notebook אמור לשמור את notes של הבעלים שלו בלבד.

א. הסבירו למה הוספת הערה ליומן אחד מופיעה גם ביומן אחר בקוד הנתון.

ב. תקנו את הבנאי כך שהמצב יהיה עצמאי, בלי לשנות את שמות המתודות.

ג. הסבירו למה self.notes=[] בתוך add אינו תיקון תקין.

ד. כתבו בדיקה ששתי הוספות ליומן אחד נשמרות ושיומן שני נשאר ריק.

```python
class Notebook:
    notes = []
    def __init__(self, owner):
        self.owner = owner
    def add(self, text):
        self.notes.append(text)
    def count(self):
        return len(self.notes)
```

### פתרון והסבר

הרשימה חייבת להיווצר מחדש עבור כל מופע בתוך __init__. איפוס בתוך add היה מוחק את ההערות הקודמות בכל הוספה.

```python
class Notebook:
    def __init__(self, owner):
        self.owner = owner
        self.notes = []
    def add(self, text):
        self.notes.append(text)
    def count(self):
        return len(self.notes)
```

notes שנוצרה בגוף המחלקה היא רשימה משותפת. כל self.notes שלא הוגדרה כתכונה של מופע מגיעה לאותה רשימת מחלקה, ולכן append נראה מכל המופעים. לאחר התיקון הבנאי מצמיד לכל אובייקט רשימה חדשה. add רק מאריכה אותה ואינה מאפסת אותה. בדיקה צריכה לבדוק גם עצמאות בין אובייקטים וגם שימור של יותר מהערה אחת באותו אובייקט.

### רמזים מדורגים

- חפשו היכן נוצרת הרשימה בפעם הראשונה.
- בנאי פועל לכל אובייקט חדש; גוף מחלקה אינו בנאי.
- התיקון צריך למנוע שיתוף בלי למחוק את ההיסטוריה.

### טעויות נפוצות

- איפוס הרשימה בכל add והיעלמות הערות קודמות.
- הוספת self לשם בלי להעביר את יצירת הרשימה לבנאי.

### דרך חלופית

- אפשר לקבל רשימת פתיחה בבנאי ולשמור עותק שלה, אך במקרה הזה בנאי שיוצר רשימה ריקה הוא הפתרון הישיר ביותר.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| אבחון מצב משותף | 4 |
| תיקון ושימור היסטוריה | 5 |
| בדיקת שני מופעים ושתי הוספות | 4 |

### בדיקות פתרון

מצב: passed

בדיקת התוצאה ומקרי קצה

```python
first = Notebook("Dana")
second = Notebook("Amir")
first.add("Plan")
first.add("Review")
assert first.count() == 2 and second.count() == 0
assert first.notes == ["Plan", "Review"]
second.add("Start")
assert first.count() == 2 and second.count() == 1
assert first.notes is not second.notes
```


## שאלה 5: בחירת מדפסת לפי זמן סיום ולא לפי מהירות בלבד (18 נקודות)

כל Printer מחזיקה rate שלם חיובי בעמודים לדקה, queued_pages שלם שאינו שלילי ו־ready בוליאני. גם pages הוא מספר שלם שאינו שלילי. finish_minutes(pages) מחשבת את מספר הדקות השלמות הדרוש לסיום התור והעבודה החדשה, בעיגול כלפי מעלה.

א. ממשו את המתודה.

ב. כתבו choose_printer(printers,pages), המחזירה את אינדקס המדפסת המוכנה שמסיימת הכי מוקדם. במקרה שוויון בוחרים את המוקדמת ברשימה; אם אין מדפסת מוכנה, מחזירים ‎-1.

ג. אסור לשנות תורים או למיין את הרשימה. הסבירו מדוע המדפסת המהירה ביותר אינה תמיד הבחירה הנכונה.

### פתרון והסבר

לעבודה של 10 עמודים, מדפסת של 20 עמודים לדקה עם תור 70 תסיים ב־4 דקות; מדפסת של 10 עמודים לדקה עם תור ריק תסיים בדקה ולכן תיבחר.

```python
class Printer:
    def __init__(self, rate, queued_pages, ready):
        self.rate = rate
        self.queued_pages = queued_pages
        self.ready = ready
    def finish_minutes(self, pages):
        return (self.queued_pages + pages + self.rate - 1) // self.rate

def choose_printer(printers, pages):
    best_index = -1
    best_minutes = 0
    for index in range(len(printers)):
        printer = printers[index]
        if printer.ready:
            minutes = printer.finish_minutes(pages)
            if best_index == -1 or minutes < best_minutes:
                best_index = index
                best_minutes = minutes
    return best_index
```

הזמן מבוסס על סך העמודים שכבר ממתינים ועל העבודה החדשה. מחלקים בקצב ומעגלים כלפי מעלה בחשבון שלם. הפונקציה בוחנת רק מדפסות מוכנות; הראשונה המתאימה מאתחלת את הבחירה, ואחר כך מחליפים רק בשיפור ממש. שימוש ב־< ולא ב־<= שומר על המדפסת הראשונה במקרה שוויון. מכיוון שרק קוראים שדות, שום תור אינו משתנה במהלך הבחירה.

### רמזים מדורגים

- זמן הסיום כולל גם עבודה שכבר ממתינה.
- שמרו אינדקס נבחר ואת הזמן שלו, לא רק קצב.
- האם צריך להחליף בחירה קיימת כאשר הזמנים שווים?

### טעויות נפוצות

- בחירה לפי rate בלבד.
- שימוש ב־<= ובחירת המדפסת האחרונה בשוויון.

### דרך חלופית

- אפשר להחזיר את האובייקט עצמו במקום אינדקס בממשק אחר, אך כאן החוזה דורש אינדקס ויש לשמור עליו.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| נוסחת זמן סיום | 5 |
| בחירה, זמינות ושבירת שוויון | 8 |
| אי־שינוי תורים ובדיקות | 5 |

### בדיקות פתרון

מצב: passed

בדיקת התוצאה ומקרי קצה

```python
printers = [Printer(20, 70, True), Printer(10, 0, True), Printer(100, 0, False)]
assert choose_printer(printers, 10) == 1
assert printers[0].queued_pages == 70 and printers[1].queued_pages == 0
assert choose_printer([], 10) == -1
assert choose_printer([Printer(10, 0, False)], 10) == -1
assert choose_printer([Printer(10, 0, True), Printer(20, 0, True)], 10) == 0
assert Printer(3, 0, True).finish_minutes(0) == 0
assert Printer(3, 0, True).finish_minutes(4) == 2
```


## שאלה 6: גל משימות שמוכן להתחיל עכשיו (21 נקודות)

Task(name, prerequisites) מייצגת משימה עם רשימת שמות של דרישות קדם, ללא כפילויות. can_start(completed,now) מחזירה True אם המשימה עצמה טרם הושלמה וכל דרישות הקדם כבר ב־completed.

א. ממשו Task כך ששינוי ברשימת דרישות הקדם המקורית לאחר הבנייה לא ישנה אותה.

ב. ממשו DelayedTask היורשת מ־Task ומוסיפה not_before; היא מוכנה רק אם תנאי הבסיס מתקיים וגם now≥not_before.

ג. כתבו ready_names(tasks,completed,now) שמחזירה את שמות כל המשימות המוכנות לפי סדרן. אין להוסיף משימות ל־completed במהלך הבדיקה.

ד. הסבירו למה משימה A שמוכנה להתחיל אינה הופכת מיד את משימה B התלויה בה למוכנה באותו גל. כל הזמנים מספרים שלמים.

### פתרון והסבר

מוכנות להתחיל אינה השלמה. אם A ללא דרישות ו־B תלויה ב־A, כאשר completed ריקה רק A מוכנה. משימה מושהית בודקת גם את דרישות הקדם וגם את הזמן.

```python
class Task:
    def __init__(self, name, prerequisites):
        self.name = name
        self.prerequisites = prerequisites[:]
    def can_start(self, completed, now):
        ready = self.name not in completed
        for name in self.prerequisites:
            if name not in completed:
                ready = False
        return ready

class DelayedTask(Task):
    def __init__(self, name, prerequisites, not_before):
        super().__init__(name, prerequisites)
        self.not_before = not_before
    def can_start(self, completed, now):
        return super().can_start(completed, now) and now >= self.not_before

def ready_names(tasks, completed, now):
    result = []
    for task in tasks:
        if task.can_start(completed, now):
            result.append(task.name)
    return result
```

הבנאי מעתיק את רשימת השמות כדי להפריד מצב פנימי מהקלט. תחילה בודקים שהמשימה עצמה לא הושלמה, ואז בודקים את דרישות הקדם. משימה חדשה ללא דרישות מוכנה, אבל משימה שהושלמה אינה מוצעת שוב. מחלקת הבן מוסיפה תנאי באמצעות super במקום לשכפל את הלולאה. ready_names מפעילה את אותה מתודה על כל אובייקט, כך שההחלפה של DelayedTask נבחרת כראוי. כל הבדיקות מתייחסות לאותו completed; משימות שנבחרו טרם הסתיימו ולכן אסור לצרף אותן אליו.

### רמזים מדורגים

- הפרידו בין מוכנות להתחיל לבין סיום משימה.
- מחלקת הבן צריכה להוסיף תנאי לבדיקת הבסיס, לא להחליף אותה.
- כל המשימות בגל חייבות להיבדק מול אותה רשימת completed.

### טעויות נפוצות

- הוספת משימה מוכנה ל־completed ופתיחת תלות מוקדם מדי.
- בדיקת זמן בלבד ב־DelayedTask בלי דרישות קדם.

### דרך חלופית

- אפשר להפריד חישוב מוכנות וביצוע לשתי פונקציות נפרדות; כאן מממשים רק את החישוב, ומשאירים את עדכון ההשלמות לשלב ביצוע עתידי.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| Task וחוזה דרישות קדם עצמאי | 6 |
| ירושה ותוספת תנאי זמן | 6 |
| גל עקבי, סדר ואי־שינוי מקור | 9 |

### בדיקות פתרון

מצב: passed

בדיקת התוצאה ומקרי קצה

```python
dependencies = ["A"]
b = Task("B", dependencies)
dependencies.append("X")
assert b.can_start(["A"], 0) is True
jobs = [Task("A", []), b, DelayedTask("C", ["A"], 10)]
completed = []
assert ready_names(jobs, completed, 20) == ["A"]
assert completed == []
assert ready_names(jobs, ["A"], 9) == ["B"]
assert ready_names(jobs, ["A"], 10) == ["B", "C"]
assert DelayedTask("D", ["X"], 0).can_start([], 100) is False
assert ready_names([], [], 0) == []
```


## הערות בקרת איכות

- דרגות הקושי וזמני הפתרון הם הערכות הוראה ויש להתאים אותם לכיתה

</div>
