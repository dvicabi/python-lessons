<div dir="rtl">

# תרגיל 76: השוואת חלונות ריבועיים ד

**נושא:** אתגרי מטריצות ולולאות מקוננות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_75.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_77.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[7, 3, 12\], \[6, 1, 7\], \[5, 7, 7\]\].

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
[[0, 0, 17], [0, 1, 23], [1, 0, 19], [1, 1, 22]]
[0, 1, 23]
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

[התרגיל הקודם](exercise_75.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_77.md)

</div>
