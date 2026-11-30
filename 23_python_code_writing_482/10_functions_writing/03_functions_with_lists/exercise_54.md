<div dir="rtl">

# תרגיל 54: פעולה על מטריצה ב

**נושא:** פונקציות עם רשימות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_53.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_55.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `row_score(row,limit)` המחזירה סכום ערכים לפחות `limit`.

- כתבו `matrix_scores(matrix,limit)` שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות.

- בדקו את \[\[4, 7, 3\], \[7, 3, 4\], \[3, 4, 7\]\] עם סף 4 ו-7, והציגו מקור.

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
[11, 11, 11]
[7, 7, 7]
[[4, 7, 3], [7, 3, 4], [3, 4, 7]]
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

matrix = [[4, 7, 3], [7, 3, 4], [3, 4, 7]]
print(matrix_scores(matrix, 4))
print(matrix_scores(matrix, 7))
print(matrix)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_53.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_55.md)

</div>
