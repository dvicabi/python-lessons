<div dir="rtl">

# תרגיל 18: רצף ערכים מתאימים ב

**נושא:** לולאות עם רשימה אחת

**מקבץ:** אתגר

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[6, 1, 9, 4, 3, 6\].

- חשבו את אורך הרצף הארוך ביותר של ערכים לפחות 5, ואת אינדקס תחילתו הראשון.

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
1 0
[1, 0, 1, 0, 0, 1]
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
numbers = [6, 1, 9, 4, 3, 6]
streak = 0
best = 0
first = -1
history = []
for i in range(len(numbers)):
    if numbers[i] >= 5:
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

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

</div>
