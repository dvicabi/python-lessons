<div dir="rtl">

# תרגיל 58: רצף פנוי בשורה ב

**נושא:** רשימות דו-ממדיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_57.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_59.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מפת ערכים \[\[6, 1, 9\], \[4, 3, 6\], \[3, 5, 6\]\].

- תא נחשב פנוי אם ערכו קטן מ-5.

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
1 0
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
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
row_index = -1
col_index = -1
for r in range(len(matrix)):
    streak = 0
    for c in range(len(matrix[r])):
        if matrix[r][c] < 5:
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

[התרגיל הקודם](exercise_57.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_59.md)

</div>
