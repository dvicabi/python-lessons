<div dir="rtl">

# פתרון אקדמיה · מבחן כתיבת קוד במבנה ארבע שאלות · B

[חזרה למבחן](exam_B.md) | [כל המבחנים](../../README.md)

## שאלה 1: רקורסיה: קידומות החורגות מסף (20 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
def count_prefix_excess(values, limit):
    def scan(i, total):
        if i == len(values):
            return 0
        total += values[i]
        return int(total > limit) + scan(i + 1, total)
    return scan(0, 0)
```

</div>

### הסבר

מעבירים סכום קידומת מצטבר לכל קריאה.

בודקים את הקידומת לאחר הוספת האיבר הנוכחי, ולכן אין סריקות חוזרות.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| תנאי עצירה | 4 |
| עדכון הקידומת | 7 |
| ספירה נכונה | 6 |
| סיבוכיות ומקרי קצה | 3 |

**אימות:** passed

example

<div dir="ltr">

```python
assert count_prefix_excess([7, -2, 3, -10, 11], 6) == 3
```

</div>

boundaries

<div dir="ltr">

```python
assert count_prefix_excess([], -1) == 0
assert count_prefix_excess([2, -2, 3], 2) == 1
assert count_prefix_excess([0,0], -1) == 2
```

</div>

---

## שאלה 2: מחרוזות: הסתרת אות בכל מילה (15 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
def mask_every_letter(text, step):
    parts = []
    position = 0
    for char in text:
        if 'a' <= char <= 'z' or 'A' <= char <= 'Z':
            position += 1
            if position % step == 0:
                parts.append('*')
            else:
                parts.append(char)
        else:
            position = 0
            parts.append(char)
    return ''.join(parts)
```

</div>

### הסבר

מונה המיקום מתאפס בכל מפריד.

לכל אות יש בדיוק תרומה אחת לפלט, ולכן האורך נשמר.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| זיהוי גבולות | 5 |
| מיקום נכון | 5 |
| שמירת מפרידים | 4 |
| מקרי קצה | 1 |

**אימות:** passed

example

<div dir="ltr">

```python
assert mask_every_letter('Abc, seven! XY', 3) == 'Ab*, se*en! XY'
```

</div>

boundaries

<div dir="ltr">

```python
assert mask_every_letter('', 2) == ''
assert mask_every_letter('ABC-1de', 2) == 'A*C-1d*'
assert mask_every_letter('a B', 1) == '* *'
```

</div>

---

## שאלה 3: מטריצות: היקף אזורי פעילות (35 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
def exposed_edges(matrix, row, col):
    if matrix[row][col] == 0:
        return 0
    count = 0
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        r, c = row + dr, col + dc
        if r < 0 or r >= len(matrix) or c < 0 or c >= len(matrix[0]):
            count += 1
        elif matrix[r][c] == 0:
            count += 1
    return count

def activity_perimeter(matrix):
    total = 0
    border = []
    for r in range(len(matrix)):
        for c in range(len(matrix[r])):
            exposed = exposed_edges(matrix, r, c)
            total += exposed
            if exposed:
                border.append((r, c))
    return total, border
```

</div>

### הסבר

כל תא תורם צלע אחת לכל שכן מחוץ לאזור.

סעיף ב מרכז את התרומות פעם אחת לכל תא, כולל קואורדינטות של תאים חשופים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| סעיף א: טיפול בתא ובגבולות | 9 |
| סעיף א: ספירת צלעות | 6 |
| סעיף ב: זימון וסכימה | 12 |
| סעיף ב: קואורדינטות וסדר | 8 |

**אימות:** passed

example

<div dir="ltr">

```python
assert activity_perimeter([[1, 1, 1, 1], [1, 0, 0, 0]]) == (12, [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0)])
```

</div>

edges

<div dir="ltr">

```python
assert exposed_edges([[1]], 0, 0) == 4
assert exposed_edges([[0]], 0, 0) == 0
assert activity_perimeter([]) == (0, [])
assert activity_perimeter([[1,1],[1,1]]) == (8, [(0,0),(0,1),(1,0),(1,1)])
```

</div>

---

## שאלה 4: מילונים: ביקורת עומס יומי (30 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
def room_daily_totals(rooms, sessions, room_id):
    found = False
    for room in rooms:
        if room['id'] == room_id:
            found = True
    if not found:
        return None
    totals = {}
    for session in sessions:
        if session['room_id'] == room_id:
            day = session['day']
            totals[day] = totals.get(day, 0) + session['seats']
    return totals

def overloaded_room_days(rooms, sessions):
    report = {}
    for room in rooms:
        totals = room_daily_totals(rooms, sessions, room['id'])
        days = []
        for day in totals:
            if totals[day] > room['capacity']:
                days.append((day, totals[day] - room['capacity']))
        report[room['name']] = days
    return report
```

</div>

### הסבר

כל דיווח תורם לסכום של חדר ויום.

החישוב אינו הערכת חפיפה בשעות, אלא סכימה יומית בהתאם לחוזה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| סעיף א: סינון חדר | 6 |
| סעיף א: צבירה | 9 |
| סעיף ב: שימוש בעזר וחישוב | 9 |
| סעיף ב: מבנה וסדר | 6 |

**אימות:** passed

example

<div dir="ltr">

```python
assert room_daily_totals([{'id': 10, 'name': 'R', 'capacity': 4}, {'id': 20, 'name': 'S', 'capacity': 2}],[{'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 2, 'seats': 1}, {'room_id': 20, 'day': 1, 'seats': 2}],10) == {1:6,2:1}
assert overloaded_room_days([{'id': 10, 'name': 'R', 'capacity': 4}, {'id': 20, 'name': 'S', 'capacity': 2}],[{'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 1, 'seats': 3}, {'room_id': 10, 'day': 2, 'seats': 1}, {'room_id': 20, 'day': 1, 'seats': 2}]) == {'R':[(1,2)],'S':[]}
```

</div>

boundaries

<div dir="ltr">

```python
assert room_daily_totals([], [], 10) is None
assert overloaded_room_days([],[]) == {}
assert overloaded_room_days([{'id':1,'name':'X','capacity':4}],[]) == {'X':[]}
```

</div>

---

## הערות בקרה

קושי וזמן הם הערכות פדגוגיות.

יש לבדוק לפני חלוקה.

solution_code: כלים מזוהים שאינם מצוינים במושגי השאלה: lists

גרסאות מקבילות במבנה ובניקוד; לא כוילו על תלמידים.

[חזרה למבחן](exam_B.md) | [כל המבחנים](../../README.md)

</div>
