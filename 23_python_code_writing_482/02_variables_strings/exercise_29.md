<div dir="rtl">

# תרגיל 29: שמירת צילום מצב

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `label`="`Math`", `points`=82.

- שמרו עותק של שני המשתנים במשתנים נפרדים.

- עדכנו `label` למחרוזת המקורית עם הסיומת -`NEW` ואת `points` בתוספת 5.

- הציגו את המצב הישן והחדש.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
Math 82
Math-NEW 87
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
label = "Math"
points = 82
old_label = label
old_points = points
label = label + "-NEW"
points += 5
print(old_label, old_points)
print(label, points)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
