<div dir="rtl">

# תרגיל 35: פולימורפיזם ברשימת אובייקטים א

**נושא:** ירושה ופולימורפיזם

**מקבץ:** בינוני

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Task` עם `units` ומתודה `cost` המחזירה `units`.

- מחלקה `HeavyTask` דורסת `cost` ומכפילה ב-3.

- צרו רשימה עם `Task(4)`, `HeavyTask(9)`, `Task(3)`.

- עברו על הרשימה, הדפיסו `cost` מכל אובייקט וסכום.

- אל תבדקו את סוג האובייקט.

## הגבלות

ירושה, `super`, דריסת מתודות ופולימורפיזם.

ללא מילונים, סטים או טאפל.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
4
27
3
Total: 34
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
    def __init__(self, units):
        self.units = units

    def cost(self):
        return self.units

class HeavyTask(Task):
    def cost(self):
        return self.units * 3

tasks = [Task(4), HeavyTask(9), Task(3)]
total = 0
for task in tasks:
    value = task.cost()
    total += value
    print(value)
print("Total:", total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

</div>
