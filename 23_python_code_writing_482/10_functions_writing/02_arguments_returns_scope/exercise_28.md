<div dir="rtl">

# תרגיל 28: משתנה מקומי ד

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בינוני

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `score`=11 מחוץ לפעולה.

- כתבו `adjust(score,bonus)` שמוסיפה `bonus` לפרמטר המקומי ומחזירה אותו.

- קראו לה עם `score`,5, הדפיסו את התוצאה, את `score` המקורי ואז תוצאה עבור `score`,6.

- המשתנה החיצוני חייב להישאר ללא שינוי.

## הגבלות

השתמשו ב-`def`, פרמטרים ובמושגי `scope` המפורשים בשאלה.

ללא מחלקות ומילונים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
16
11
17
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
score = 11
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 5))
print(score)
print(adjust(score, 6))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

</div>
