<div dir="rtl">

# תרגיל 55: פעולה על מטריצה ג

**נושא:** פונקציות עם רשימות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_54.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_56.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `row_score(row,limit)` המחזירה סכום ערכים לפחות `limit`.

- כתבו `matrix_scores(matrix,limit)` שקוראת לה לכל שורה ומחזירה רשימה של ניקוד השורות.

- בדקו את \[\[5, 9, 4\], \[9, 4, 5\], \[4, 5, 9\]\] עם סף 5 ו-9, והציגו מקור.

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
[14, 14, 14]
[9, 9, 9]
[[5, 9, 4], [9, 4, 5], [4, 5, 9]]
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

matrix = [[5, 9, 4], [9, 4, 5], [4, 5, 9]]
print(matrix_scores(matrix, 5))
print(matrix_scores(matrix, 9))
print(matrix)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_54.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_56.md)

</div>
