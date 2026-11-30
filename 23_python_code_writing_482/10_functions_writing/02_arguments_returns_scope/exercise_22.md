<div dir="rtl">

# תרגיל 22: פרמטר ברירת מחדל ב

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_21.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_23.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `scale(value,factor=3)` שמחזירה מכפלה.

- קראו לה עם 4 בלבד, עם 4,7 ועם 0.

- הדפיסו כל תוצאה.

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
12
28
0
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
def scale(value, factor=3):
    return value * factor

print(scale(4))
print(scale(4, 7))
print(scale(0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_21.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_23.md)

</div>
