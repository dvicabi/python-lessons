<div dir="rtl">

# תרגיל 11: עדכון ציון

**נושא:** משתנים ומחרוזות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו ציון 76.

- הדפיסו `Before`.

- הוסיפו 8 לציון באמצעות השמה למשתנה, והדפיסו `After`.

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
Before: 76
After: 84
Change: 8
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
grade = 76
old = grade
print("Before:", old)
grade = grade + 8
print("After:", grade)
print("Change:", grade - old)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

</div>
