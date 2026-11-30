<div dir="rtl">

# תרגיל 73: השוואת חלונות ריבועיים א

**נושא:** אתגרי מטריצות ולולאות מקוננות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_72.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_74.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[3, 8, 5\], \[2, 7, 8\], \[2, 4, 3\]\].

- חשבו סכום כל חלון בגודל 2`x2` (כולל חפיפה).

- הדפיסו רשומות \[שורה,עמודה,סכום\] ובחרו את החלון בעל סכום מרבי, בשוויון הראשון.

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
[[0, 0, 20], [0, 1, 28], [1, 0, 15], [1, 1, 22]]
[0, 1, 28]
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
windows = []
best = -1
for r in range(len(matrix) - 1):
    for c in range(len(matrix[0]) - 1):
        total = 0
        for dr in range(2):
            for dc in range(2):
                total += matrix[r + dr][c + dc]
        windows.append([r, c, total])
        if best == -1 or total > windows[best][2]:
            best = len(windows) - 1
print(windows)
print(windows[best])
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_72.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_74.md)

</div>
