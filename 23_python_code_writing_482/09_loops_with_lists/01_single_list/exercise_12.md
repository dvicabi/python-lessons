<div dir="rtl">

# תרגיל 12: שיא וערך ראשון ד

**נושא:** לולאות עם רשימה אחת

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[7, 3, 12, 6, 1, 7\].

- מצאו את הערך הראשון הגדול ביותר ואת מיקומו, וספרו כמה ערכים שווים לו.

- אם הרשימה ריקה הדפיסו `EMPTY`.

- אין להשתמש ב-`max` או `count`.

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
12 2 1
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
index = -1
best = 0
count = 0
for i in range(len(numbers)):
    if index == -1 or numbers[i] > best:
        index = i
        best = numbers[i]
        count = 1
    elif numbers[i] == best:
        count += 1
if index == -1:
    print("EMPTY")
else:
    print(best, index, count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

</div>
