<div dir="rtl">

# תרגיל 56: פעולה על מטריצה ד

**נושא:** פונקציות עם רשימות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_55.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_57.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `row_score(row,limit)` המחזירה סכום ערכים לפחות `limit`.

- כתבו `matrix_scores(matrix,limit)` שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות.

- בדקו את \[\[6, 11, 5\], \[11, 5, 6\], \[5, 6, 11\]\] עם סף 6 ו-11, והציגו מקור.

## הגבלות

רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[17, 17, 17]
[11, 11, 11]
[[6, 11, 5], [11, 5, 6], [5, 6, 11]]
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
def row_score(row, limit):
    total = 0
    for value in row:
        if value >= limit:
            total += value
    return total

def matrix_scores(matrix, limit):
    result = []
    for row in matrix:
        result.append(row_score(row, limit))
    return result

matrix = [[6, 11, 5], [11, 5, 6], [5, 6, 11]]
print(matrix_scores(matrix, 6))
print(matrix_scores(matrix, 11))
print(matrix)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_55.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_57.md)

</div>
