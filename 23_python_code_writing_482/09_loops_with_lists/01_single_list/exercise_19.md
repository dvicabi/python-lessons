<div dir="rtl">

# תרגיל 19: רצף ערכים מתאימים ג

**נושא:** לולאות עם רשימה אחת

**מקבץ:** אתגר

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[2, 11, 4, 8, 5, 2\].

- חשבו את אורך הרצף הארוך ביותר של ערכים לפחות 6, ואת אינדקס תחילתו הראשון.

- הדפיסו 0 ו-1- אם אין רצף.

- שמרו גם את רצף הספירות אחרי כל איבר.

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
1 1
[0, 1, 0, 1, 0, 0]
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
streak = 0
best = 0
first = -1
history = []
for i in range(len(numbers)):
    if numbers[i] >= 6:
        streak += 1
        if streak > best:
            best = streak
            first = i - streak + 1
    else:
        streak = 0
    history.append(streak)
print(best, first)
print(history)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

</div>
