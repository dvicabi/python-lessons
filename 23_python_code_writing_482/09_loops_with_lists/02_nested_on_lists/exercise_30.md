<div dir="rtl">

# תרגיל 30: חיתוך שתי רשימות ב

**נושא:** לולאות מקוננות על רשימות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונות `a`=\[6, 1, 9, 4, 3, 6\] ו-`b`=\[3, 6, 5, 9\].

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
[6, 9, 3]
2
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
a = [6, 1, 9, 4, 3, 6]
b = [3, 6, 5, 9]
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

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

</div>
