<div dir="rtl">

# תרגיל 30: שמירת צילום מצב

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `label`="`Python`", `points`=91.

- שמרו עותק של שני המשתנים במשתנים נפרדים.

- עדכנו `label` למחרוזת המקורית עם הסיומת -`NEW` ואת `points` בתוספת 3.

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
Python 91
Python-NEW 94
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
label = "Python"
points = 91
old_label = label
old_points = points
label = label + "-NEW"
points += 3
print(old_label, old_points)
print(label, points)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_29.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_31.md)

</div>
