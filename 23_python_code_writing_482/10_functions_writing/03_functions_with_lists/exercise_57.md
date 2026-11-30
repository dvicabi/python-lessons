<div dir="rtl">

# תרגיל 57: העתקה עמוקה ועדכון א

**נושא:** פונקציות עם רשימות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_56.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_58.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `copy_matrix(matrix)` היוצרת עותק עצמאי של כל שורה.

- כתבו `update_diagonal(matrix,bonus)` שקוראת לה ומגדילה אלכסון ראשי של מטריצה ריבועית ב-`bonus`, ומחזירה את העותק.

- בדקו על \[\[3, 5, 2\], \[5, 2, 3\], \[2, 3, 5\]\] עם 2; הדפיסו מקור ותוצאה.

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
[[5, 5, 2], [5, 4, 3], [2, 3, 7]]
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
def copy_matrix(matrix):
    result = []
    for row in matrix:
        line = []
        for value in row:
            line.append(value)
        result.append(line)
    return result

def update_diagonal(matrix, bonus):
    result = copy_matrix(matrix)
    for i in range(len(result)):
        result[i][i] += bonus
    return result

matrix = [[3, 5, 2], [5, 2, 3], [2, 3, 5]]
print(update_diagonal(matrix, 2))
print(matrix)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_56.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_58.md)

</div>
