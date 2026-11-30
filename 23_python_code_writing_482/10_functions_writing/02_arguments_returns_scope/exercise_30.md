<div dir="rtl">

# תרגיל 30: מנגנון צבירה גלובלי ב

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בינוני

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `counter`=4.

- כתבו פעולה `record(amount)` שמעדכנת `counter` החיצוני באמצעות `global` ומחזירה את ערכו החדש.

- קראו לפעולה עם 7 ואז 3, הדפיסו את התוצאות ואת `counter` הסופי.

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
11
14
14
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
counter = 4
def record(amount):
    global counter
    counter += amount
    return counter

print(record(7))
print(record(3))
print(counter)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

</div>
