<div dir="rtl">

# תרגיל 26: משתנה מקומי ב

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בינוני

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `score`=7 מחוץ לפעולה.

- כתבו `adjust(score,bonus)` שמוסיפה `bonus` לפרמטר המקומי ומחזירה אותו.

- קראו לה עם `score`,3, הדפיסו את התוצאה, את `score` המקורי ואז תוצאה עבור `score`,4.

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
10
7
11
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
score = 7
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 3))
print(score)
print(adjust(score, 4))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

</div>
