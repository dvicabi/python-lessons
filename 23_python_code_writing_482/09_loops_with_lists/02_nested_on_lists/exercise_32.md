<div dir="rtl">

# תרגיל 32: חיתוך שתי רשימות ד

**נושא:** לולאות מקוננות על רשימות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונות `a`=\[7, 3, 12, 6, 1, 7\] ו-`b`=\[5, 7, 7, 12\].

- בנו רשימה חדשה של ערכים שמופיעים בשתיהן, ללא כפילות, לפי סדר ההופעה ב-`a`.

- חשבו גם כמה ערכים ב-`a` (כולל חזרות) אינם מופיעים ב-`b`.

## הגבלות

רשימות ולולאות מקוננות; אין להשתמש במבני נתונים אחרים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[7, 12]
3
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
a = [7, 3, 12, 6, 1, 7]
b = [5, 7, 7, 12]
common = []
missing = 0
for value in a:
    found = False
    for other in b:
        if value == other:
            found = True
    if found:
        if value not in common:
            common.append(value)
    else:
        missing += 1
print(common)
print(missing)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

</div>
