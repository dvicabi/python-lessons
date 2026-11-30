<div dir="rtl">

# תרגיל 60: רצף פנוי בשורה ד

**נושא:** רשימות דו-ממדיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_59.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מפת ערכים \[\[7, 3, 12\], \[6, 1, 7\], \[5, 7, 7\]\].

- תא נחשב פנוי אם ערכו קטן מ-7.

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
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
row_index = -1
col_index = -1
for r in range(len(matrix)):
    streak = 0
    for c in range(len(matrix[r])):
        if matrix[r][c] < 7:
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

[התרגיל הקודם](exercise_59.md) | [כל תרגילי הנושא](README.md)

</div>
