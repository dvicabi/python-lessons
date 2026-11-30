<div dir="rtl">

# תרגיל 10: עדכון ציון

**נושא:** משתנים ומחרוזות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו ציון 91.

- הדפיסו `Before`.

- הוסיפו 3 לציון באמצעות השמה למשתנה, והדפיסו `After`.

- הדפיסו את הפרש הציונים באמצעות ערך שמור.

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
Before: 91
After: 94
Change: 3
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
grade = 91
old = grade
print("Before:", old)
grade = grade + 3
print("After:", grade)
print("Change:", grade - old)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

</div>
