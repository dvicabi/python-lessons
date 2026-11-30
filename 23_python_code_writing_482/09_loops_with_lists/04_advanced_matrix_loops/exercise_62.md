<div dir="rtl">

# תרגיל 62: השוואת שורות לפי עמודות ב

**נושא:** אתגרי מטריצות ולולאות מקוננות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_61.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_63.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[6, 1, 9\], \[4, 3, 6\], \[3, 5, 6\]\].

- לכל שורה `i`, השוו כל תא לערכים באותה עמודה בכל השורות האחרות.

- ספרו כמה השוואות בהן ערך התא גדול לפחות ב-3 מערך אחר.

- הדפיסו רשימה של הספירות לכל שורה וסכום כולל.

## הגבלות

שלוש לולאות או יותר לפי הצורך, רשימות ותנאים.

ללא פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[3, 0, 1]
4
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
counts = []
grand = 0
for i in range(len(matrix)):
    count = 0
    for c in range(len(matrix[i])):
        for j in range(len(matrix)):
            if i != j and matrix[i][c] - matrix[j][c] >= 3:
                count += 1
    counts.append(count)
    grand += count
print(counts)
print(grand)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_61.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_63.md)

</div>
