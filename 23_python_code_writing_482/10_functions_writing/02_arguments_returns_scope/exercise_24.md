<div dir="rtl">

# תרגיל 24: פרמטר ברירת מחדל ד

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `scale(value,factor=5)` שמחזירה מכפלה.

- קראו לה עם 6 בלבד, עם 6,11 ועם 0.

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
30
66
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
def scale(value, factor=5):
    return value * factor

print(scale(6))
print(scale(6, 11))
print(scale(0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

</div>
