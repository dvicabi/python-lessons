<div dir="rtl">

# תרגיל 77: איזון משאבים בין שורות א

**נושא:** אתגרי מטריצות ולולאות מקוננות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_76.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_78.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[3, 8, 5\], \[2, 7, 8\], \[2, 4, 3\]\].

- בצעו 2 סבבים.

- בכל סבב ובכל עמודה, מצאו את התא הגדול ביותר והתא הקטן ביותר (בשוויון הראשון).

- אם ההפרש לפחות 2, העבירו יחידה אחת מהגדול לקטן.

- הדפיסו מטריצה אחרי כל סבב ומספר העברות כולל.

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
[[3, 7, 5], [2, 7, 7], [2, 5, 4]]
[[3, 6, 5], [2, 7, 6], [2, 6, 5]]
Moves: 4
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
moves = 0
for turn in range(2):
    for c in range(len(matrix[0])):
        high = 0
        low = 0
        for r in range(len(matrix)):
            if matrix[r][c] > matrix[high][c]:
                high = r
            if matrix[r][c] < matrix[low][c]:
                low = r
        if matrix[high][c] - matrix[low][c] >= 2:
            matrix[high][c] -= 1
            matrix[low][c] += 1
            moves += 1
    print(matrix)
print("Moves:", moves)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_76.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_78.md)

</div>
