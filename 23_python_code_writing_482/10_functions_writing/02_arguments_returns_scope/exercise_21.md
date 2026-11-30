<div dir="rtl">

# תרגיל 21: פרמטר ברירת מחדל א

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `scale(value,factor=2)` שמחזירה מכפלה.

- קראו לה עם 3 בלבד, עם 3,5 ועם 0.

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
6
15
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
def scale(value, factor=2):
    return value * factor

print(scale(3))
print(scale(3, 5))
print(scale(0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

</div>
