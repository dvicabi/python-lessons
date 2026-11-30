<div dir="rtl">

# תרגיל 53: פעולה על מטריצה א

**נושא:** פונקציות עם רשימות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_52.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_54.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `row_score(row,limit)` המחזירה סכום ערכים לפחות `limit`.

- כתבו `matrix_scores(matrix,limit)` שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות.

- בדקו את \[\[3, 5, 2\], \[5, 2, 3\], \[2, 3, 5\]\] עם סף 3 ו-5, והציגו מקור.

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
[8, 8, 8]
[5, 5, 5]
[[3, 5, 2], [5, 2, 3], [2, 3, 5]]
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

matrix = [[3, 5, 2], [5, 2, 3], [2, 3, 5]]
print(matrix_scores(matrix, 3))
print(matrix_scores(matrix, 5))
print(matrix)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_52.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_54.md)

</div>
