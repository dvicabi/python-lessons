<div dir="rtl">

# תרגיל 20: ניהול אוסף אובייקטים ב

**נושא:** בנאים ומתודות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Task` עם `code`,`minutes` ומתודה `fits(free)` שמחזירה האם דקות מספיקות.

- כתבו מחלקה `Planner` עם `free` ומתודה `choose(tasks)` שבוחרת משימה ראשונה מתאימה בעלת משך מינימלי, מפחיתה זמן ומחזירה `code` או -1.

- צרו משימות (11,12), (12,6), (13,5); זמן התחלתי 12; קראו ל-`choose` פעמיים (רשימת המשימות אינה משתנה ומותר לחזור על משימה) והדפיסו קוד וזמן.

## הגבלות

`__init__`, `self`, מתודות, שינוי מצב והרכבת אובייקטים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
13 7
13 2
```

</div>

---

## פתרון לדוגמה

כתבו והריצו את הפתרון שלכם בקובץ Python נפרד לפני פתיחת הפתרון.

<details>

<summary>לחצו להצגת הפתרון</summary>

<div dir="ltr">

<!-- EXAMPLE SOLUTION START -->

```python
class Task:
    def __init__(self, code, minutes):
        self.code = code
        self.minutes = minutes

    def fits(self, free):
        return self.minutes <= free

class Planner:
    def __init__(self, free):
        self.free = free

    def choose(self, tasks):
        best = -1
        for i in range(len(tasks)):
            if tasks[i].fits(self.free):
                if best == -1 or tasks[i].minutes < tasks[best].minutes:
                    best = i
        if best == -1:
            return -1
        self.free -= tasks[best].minutes
        return tasks[best].code

tasks = [Task(11, 12), Task(12, 6), Task(13, 5)]
planner = Planner(12)
print(planner.choose(tasks), planner.free)
print(planner.choose(tasks), planner.free)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md)

</div>
