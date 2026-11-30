<div dir="rtl">

# תרגיל 46: סיכום עמודות ב

**נושא:** רשימות דו-ממדיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_45.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_47.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה מלבנית \[\[6, 1, 9\], \[4, 3, 6\], \[3, 5, 6\]\].

- חשבו סכום לכל עמודה ואת אינדקס העמודה בעלת הסכום הגדול ביותר, בשוויון הראשונה.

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
[13, 9, 21]
2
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
sums = []
best = -1
for c in range(len(matrix[0])):
    total = 0
    for r in range(len(matrix)):
        total += matrix[r][c]
    sums.append(total)
    if best == -1 or total > sums[best]:
        best = c
print(sums)
print(best)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_45.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_47.md)

</div>
