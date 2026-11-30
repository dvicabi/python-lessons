<div dir="rtl">

# תרגיל 29: מנגנון צבירה גלובלי א

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בינוני

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `counter`=3.

- כתבו פעולה `record(amount)` שמעדכנת `counter` החיצוני באמצעות `global` ומחזירה את ערכו החדש.

- קראו לפעולה עם 5 ואז 2, הדפיסו את התוצאות ואת `counter` הסופי.

## הגבלות

השתמשו ב-`def`, פרמטרים ובמושגי `scope` המפורשים בשאלה.

ללא מחלקות ומילונים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
8
10
10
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
counter = 3
def record(amount):
    global counter
    counter += amount
    return counter

print(record(5))
print(record(2))
print(counter)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
