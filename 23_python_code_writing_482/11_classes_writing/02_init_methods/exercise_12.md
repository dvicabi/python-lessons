<div dir="rtl">

# תרגיל 12: בנאי ותצוגה ב

**נושא:** בנאים ומתודות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Meter` עם `__init__(self,name,value)` השומרת את שני הערכים.

- מתודה `report` מחזירה רשימה \[`name`,`value`\].

- צרו `M1` עם 6 ו-`M2` עם 12; הדפיסו את `report` של כל אחד.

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
['M1', 6]
['M2', 12]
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
class Meter:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def report(self):
        return [self.name, self.value]

first = Meter("M1", 6)
second = Meter("M2", 12)
print(first.report())
print(second.report())
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

</div>
