<div dir="rtl">

# תרגיל 31: שמירת צילום מצב

**נושא:** משתנים ומחרוזות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `label`="`Art`", `points`=76.

- שמרו עותק של שני המשתנים במשתנים נפרדים.

- עדכנו `label` למחרוזת המקורית עם הסיומת -`NEW` ואת `points` בתוספת 8.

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
Art 76
Art-NEW 84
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
label = "Art"
points = 76
old_label = label
old_points = points
label = label + "-NEW"
points += 8
print(old_label, old_points)
print(label, points)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

</div>
