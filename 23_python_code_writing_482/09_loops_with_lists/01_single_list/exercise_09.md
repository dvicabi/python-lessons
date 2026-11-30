<div dir="rtl">

# תרגיל 09: שיא וערך ראשון א

**נושא:** לולאות עם רשימה אחת

**מקבץ:** בינוני

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[3, 8, 5, 2, 7, 8\].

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
8 1 2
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

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

</div>
