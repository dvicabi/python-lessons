<div dir="rtl">

# תרגיל 13: סכום רץ עם תקרה א

**נושא:** לולאות עם רשימה אחת

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_12.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_14.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[3, 8, 5, 2, 7, 8\] ותקציב 12.

- עברו לפי הסדר.

- ערך מתקבל אם אינו חורג מהתקציב שנותר, אחרת נדחה.

- צרו רשימת יתרות אחרי כל איבר, רשימת אינדקסים שנדחו ודוח סופי.

## הגבלות

רשימות ולולאות, תנאים וחשבון.

ללא פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[9, 1, 1, 1, 1, 1]
[2, 3, 4, 5]
1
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
numbers = [3, 8, 5, 2, 7, 8]
left = 12
history = []
denied = []
for i in range(len(numbers)):
    if numbers[i] <= left:
        left -= numbers[i]
    else:
        denied.append(i)
    history.append(left)
print(history)
print(denied)
print(left)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_12.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_14.md)

</div>
