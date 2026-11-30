<div dir="rtl">

# תרגיל 45: סיכום עמודות א

**נושא:** רשימות דו-ממדיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_44.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_46.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה מלבנית \[\[3, 8, 5\], \[2, 7, 8\], \[2, 4, 3\]\].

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
[7, 19, 16]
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
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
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

[התרגיל הקודם](exercise_44.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_46.md)

</div>
