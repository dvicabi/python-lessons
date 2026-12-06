<div dir="rtl">

# אקדמיה · מבחן כתיבת קוד במבנה ארבע שאלות

**מסלול:** אקדמיה · כתיבת קוד

**גרסה:** B

**משך:** 120 דקות

**ניקוד:** 100 נקודות

[כל המבחנים](../../README.md) | [לפתרון המלא](solution_B.md) | [רמזים ודרכי פתרון](guide_B.md)

---

## הנחיות

פתרו בקובץ Python נפרד. השתמשו בחתימות הפונקציות הנתונות ללא שינוי שמות ופרמטרים.

מותר להוסיף פונקציות עזר. בדיקות יתבצעו מתוך main בלבד.

אין לכתוב קוד מחוץ לפונקציות. הקפידו על יעילות ומקרי קצה.

**עומק קינון מרבי:** 3

---

## שאלה 1: רקורסיה: קידומות החורגות מסף (20 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו פונקציה count_prefix_excess המקבלת רשימת מספרים שלמים וסף שלם.

קידומת היא מקטע לא ריק שמתחיל באינדקס 0.

החזירו את מספר הקידומות שסכום איבריהן גדול ממש מהסף.

הרשימה עשויה לכלול מספרים שליליים.

אין לשנות את הקלט.

חובה להשתמש ברקורסיה בלבד, ללא לולאות, חיתוך רשימות או sum.

נדרש זמן O(n).

דוגמה: עבור values=[7, -2, 3, -10, 11] ו־limit=6, התוצאה 3.

רשימה ריקה מחזירה 0.

<div dir="ltr">

```python
def count_prefix_excess(values, limit):
    pass
```

</div>

### דוגמאות הרצה

<div dir="ltr">

```python
count_prefix_excess([7, -2, 3, -10, 11], 6)
# 3
```

</div>

---

## שאלה 2: מחרוזות: הסתרת אות בכל מילה (15 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

כתבו mask_every_letter(text, step).

בכל מילה (רצף מרבי של אותיות באנגלית) החליפו כל אות שמיקומה במילה מתחלק ב־step בכוכבית.

המיקום הראשון הוא 1.

כל מפריד נשמר בדיוק.

step חיובי.

אין לשנות אותיות אחרות או להשתמש בביטויים רגולריים.

דוגמה: mask_every_letter(<span dir="ltr"><code>'Abc, seven! XY'</code></span>, 3) מחזירה <span dir="ltr"><code>'Ab*, se*en! XY'</code></span>.

נדרש זמן ליניארי באורך הטקסט.

<div dir="ltr">

```python
def mask_every_letter(text, step):
    pass
```

</div>

### דוגמאות הרצה

<div dir="ltr">

```python
mask_every_letter('Abc, seven! XY', 3)
# 'Ab*, se*en! XY'
```

</div>

---

## שאלה 3: מטריצות: היקף אזורי פעילות (35 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

נתונה מטריצה מלבנית של אפסים ואחדות.

אחד מייצג תא פעילות.

צלע חשופה של תא פעילות היא צלע הגובלת באפס או מחוץ למטריצה.

אלכסונים אינם צלעות.

סעיף א (15 נקודות): כתבו exposed_edges(matrix, row, col).

אם התא אינו תא פעילות החזירו 0, אחרת החזירו את מספר צלעותיו החשופות.

row ו־col חוקיים.

סעיף ב (20 נקודות): כתבו activity_perimeter(matrix).

חובה להשתמש בסעיף א.

החזירו זוג (total_edges, border_cells): סכום הצלעות החשופות ורשימת קואורדינטות של כל תאי הפעילות שלהם לפחות צלע חשופה, בסדר שורות ועמודות.

אין לשנות את המטריצה.

מטריצה ללא תאים מחזירה (0, []).

נדרש O(rows*cols).

דוגמה: עבור matrix=[[1, 1, 1, 1], [1, 0, 0, 0]], היקף הפעילות הוא 12.

<div dir="ltr">

```python
def exposed_edges(matrix, row, col):
    pass


def activity_perimeter(matrix):
    pass
```

</div>

### דוגמאות הרצה

<div dir="ltr">

```python
activity_perimeter([[1, 1, 1, 1], [1, 0, 0, 0]])
# (12, [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0)])
```

</div>

---

## שאלה 4: מילונים: ביקורת עומס יומי (30 נקודות)

כתבו תוכנית המקיימת את הדרישות הבאות.

נתונים rooms (מילונים עם id,name,capacity) ו־sessions (מילונים עם room_id,day,seats).

כל מזהה חדר ייחודי, כל הפגישות משויכות לחדר קיים, day מספר שלם חיובי ו־seats חיובי.

כל הפגישות באותו יום נסכמות יחד לפי חוזה השאלה.

סעיף א (15 נקודות): כתבו room_daily_totals(rooms,sessions,room_id).

החזירו מילון מיום לסך המקומות המבוקשים בחדר באותו יום.

חדר שאינו קיים מחזיר None.

חדר ללא פגישות מחזיר מילון ריק.

סעיף ב (15 נקודות): כתבו overloaded_room_days(rooms,sessions).

חובה להשתמש בסעיף א.

החזירו מילון משם חדר לרשימת זוגות (day, excess) עבור ימים שבהם סך הביקוש גדול מהקיבולת.

סדר הימים לפי הופעתם הראשונה בדיווחים.

כל חדר מופיע, כולל חדרים ללא חריגות.

אין לשנות קלט.

דוגמה: rooms=[{<span dir="ltr"><code>'id'</code></span>: 10, <span dir="ltr"><code>'name'</code></span>: <span dir="ltr"><code>'R'</code></span>, <span dir="ltr"><code>'capacity'</code></span>: 4}, {<span dir="ltr"><code>'id'</code></span>: 20, <span dir="ltr"><code>'name'</code></span>: <span dir="ltr"><code>'S'</code></span>, <span dir="ltr"><code>'capacity'</code></span>: 2}]

sessions=[{<span dir="ltr"><code>'room_id'</code></span>: 10, <span dir="ltr"><code>'day'</code></span>: 1, <span dir="ltr"><code>'seats'</code></span>: 3}, {<span dir="ltr"><code>'room_id'</code></span>: 10, <span dir="ltr"><code>'day'</code></span>: 1, <span dir="ltr"><code>'seats'</code></span>: 3}, {<span dir="ltr"><code>'room_id'</code></span>: 10, <span dir="ltr"><code>'day'</code></span>: 2, <span dir="ltr"><code>'seats'</code></span>: 1}, {<span dir="ltr"><code>'room_id'</code></span>: 20, <span dir="ltr"><code>'day'</code></span>: 1, <span dir="ltr"><code>'seats'</code></span>: 2}]

התוצאה היא {<span dir="ltr"><code>'R'</code></span>: [(1, 2)], <span dir="ltr"><code>'S'</code></span>: []}.

<div dir="ltr">

```python
def room_daily_totals(rooms, sessions, room_id):
    pass


def overloaded_room_days(rooms, sessions):
    pass
```

</div>

### דוגמאות הרצה

<div dir="ltr">

```python
room_daily_totals([{'id': 10, 'name': 'R', 'capacity': 4}, {'id': 20, 'name': 'S', 'capacity': 2}],[{'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 2, 'seats': 1}, {'room_id': 20, 'day': 1, 'seats': 2}],10)
# {1:6,2:1}

overloaded_room_days([{'id': 10, 'name': 'R', 'capacity': 4}, {'id': 20, 'name': 'S', 'capacity': 2}],[{'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 2, 'seats': 1}, {'room_id': 20, 'day': 1, 'seats': 2}])
# {'R':[(1,2)],'S':[]}
```

</div>

---

[כל המבחנים](../../README.md) | [לפתרון המלא](solution_B.md) | [רמזים ודרכי פתרון](guide_B.md)

</div>
