<div dir="rtl">

# תרגיל 32: שמירת צילום מצב

**נושא:** משתנים ומחרוזות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `label`="`Science`", `points`=88.

- שמרו עותק של שני המשתנים במשתנים נפרדים.

- עדכנו `label` למחרוזת המקורית עם הסיומת -`NEW` ואת `points` בתוספת 2.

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
Science 88
Science-NEW 90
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
label = "Science"
points = 88
old_label = label
old_points = points
label = label + "-NEW"
points += 2
print(old_label, old_points)
print(label, points)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

</div>
