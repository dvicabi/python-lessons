<div dir="rtl">

# תרגיל 23: פרמטר ברירת מחדל ג

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_22.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_24.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `scale(value,factor=4)` שמחזירה מכפלה.

- קראו לה עם 5 בלבד, עם 5,9 ועם 0.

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
20
45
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
def scale(value, factor=4):
    return value * factor

print(scale(5))
print(scale(5, 9))
print(scale(0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_22.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_24.md)

</div>
