<div dir="rtl">

# תרגיל 31: מנגנון צבירה גלובלי ג

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `counter`=5.

- כתבו פעולה `record(amount)` שמעדכנת `counter` החיצוני באמצעות `global` ומחזירה את ערכו החדש.

- קראו לפעולה עם 9 ואז 4, הדפיסו את התוצאות ואת `counter` הסופי.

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
14
18
18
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
counter = 5
def record(amount):
    global counter
    counter += amount
    return counter

print(record(9))
print(record(4))
print(counter)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

</div>
