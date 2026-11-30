<div dir="rtl">

# תרגיל 15: סכום רץ עם תקרה ג

**נושא:** לולאות עם רשימה אחת

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_14.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_16.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[2, 11, 4, 8, 5, 2\] ותקציב 18.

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
[16, 5, 1, 1, 1, 1]
[3, 4, 5]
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
numbers = [2, 11, 4, 8, 5, 2]
left = 18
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

[התרגיל הקודם](exercise_14.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_16.md)

</div>
