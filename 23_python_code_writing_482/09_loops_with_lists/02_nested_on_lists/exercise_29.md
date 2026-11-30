<div dir="rtl">

# תרגיל 29: חיתוך שתי רשימות א

**נושא:** לולאות מקוננות על רשימות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונות `a`=\[3, 8, 5, 2, 7, 8\] ו-`b`=\[2, 3, 4, 5\].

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
[3, 5, 2]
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
a = [3, 8, 5, 2, 7, 8]
b = [2, 3, 4, 5]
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

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
