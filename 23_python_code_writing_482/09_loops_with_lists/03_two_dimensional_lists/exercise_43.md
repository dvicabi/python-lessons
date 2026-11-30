<div dir="rtl">

# תרגיל 43: סיכום שורות ג

**נושא:** רשימות דו-ממדיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_42.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_44.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[2, 11, 4\], \[8, 5, 2\], \[4, 6, 2\]\].

- בנו רשימה של סכומי שורות ורשימה של מספר הערכים לפחות 6 בכל שורה.

- הדפיסו גם סכום כל הערכים.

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
[17, 15, 12]
[1, 1, 1]
44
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
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 6:
            count += 1
    sums.append(total)
    hits.append(count)
    grand += total
print(sums)
print(hits)
print(grand)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_42.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_44.md)

</div>
