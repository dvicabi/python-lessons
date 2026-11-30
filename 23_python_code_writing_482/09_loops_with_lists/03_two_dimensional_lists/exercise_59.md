<div dir="rtl">

# תרגיל 59: רצף פנוי בשורה ג

**נושא:** רשימות דו-ממדיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_58.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_60.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מפת ערכים \[\[2, 11, 4\], \[8, 5, 2\], \[4, 6, 2\]\].

- תא נחשב פנוי אם ערכו קטן מ-6.

- מצאו את הרצף הראשון של שני תאים פנויים רצופים באותה שורה, בסריקה משורה ראשונה ומשמאל לימין.

- הדפיסו שורה ועמודת התחלה, או -1 -1.

## הגבלות

מטריצות כרשימות מקוננות, לולאות ותנאים בלבד.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
1 1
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
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
row_index = -1
col_index = -1
for r in range(len(matrix)):
    streak = 0
    for c in range(len(matrix[r])):
        if matrix[r][c] < 6:
            streak += 1
            if streak >= 2 and row_index == -1:
                row_index = r
                col_index = c - 1
        else:
            streak = 0
print(row_index, col_index)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_58.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_60.md)

</div>
