<div dir="rtl">

# תרגיל 25: משתנה מקומי א

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `score`=5 מחוץ לפעולה.

- כתבו `adjust(score,bonus)` שמוסיפה `bonus` לפרמטר המקומי ומחזירה אותו.

- קראו לה עם `score`,2, הדפיסו את התוצאה, את `score` המקורי ואז תוצאה עבור `score`,3.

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
7
5
8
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
score = 5
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 2))
print(score)
print(adjust(score, 3))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

</div>
