<div dir="rtl">

# תרגיל 32: מנגנון צבירה גלובלי ד

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `counter`=6.

- כתבו פעולה `record(amount)` שמעדכנת `counter` החיצוני באמצעות `global` ומחזירה את ערכו החדש.

- קראו לפעולה עם 11 ואז 5, הדפיסו את התוצאות ואת `counter` הסופי.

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
17
22
22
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
counter = 6
def record(amount):
    global counter
    counter += amount
    return counter

print(record(11))
print(record(5))
print(counter)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

</div>
