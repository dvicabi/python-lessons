<div dir="rtl">

# תרגיל 47: סיכום עמודות ג

**נושא:** רשימות דו-ממדיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_46.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_48.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה מלבנית \[\[2, 11, 4\], \[8, 5, 2\], \[4, 6, 2\]\].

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
[14, 22, 8]
1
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

[התרגיל הקודם](exercise_46.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_48.md)

</div>
