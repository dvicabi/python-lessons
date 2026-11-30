<div dir="rtl">

# תרגיל 16: סכום רץ עם תקרה ד

**נושא:** לולאות עם רשימה אחת

**מקבץ:** אתגר

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[7, 3, 12, 6, 1, 7\] ותקציב 21.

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
[14, 11, 11, 5, 4, 4]
[2, 5]
4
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
numbers = [7, 3, 12, 6, 1, 7]
left = 21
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

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

</div>
