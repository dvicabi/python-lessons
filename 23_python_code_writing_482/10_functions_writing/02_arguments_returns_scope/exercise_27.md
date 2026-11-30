<div dir="rtl">

# תרגיל 27: משתנה מקומי ג

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** בינוני

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `score`=9 מחוץ לפעולה.

- כתבו `adjust(score,bonus)` שמוסיפה `bonus` לפרמטר המקומי ומחזירה אותו.

- קראו לה עם `score`,4, הדפיסו את התוצאה, את `score` המקורי ואז תוצאה עבור `score`,5.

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
13
9
14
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
score = 9
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 4))
print(score)
print(adjust(score, 5))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

</div>
