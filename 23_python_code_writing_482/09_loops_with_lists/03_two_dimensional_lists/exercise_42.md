<div dir="rtl">

# תרגיל 42: סיכום שורות ב

**נושא:** רשימות דו-ממדיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_41.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_43.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[6, 1, 9\], \[4, 3, 6\], \[3, 5, 6\]\].

- בנו רשימה של סכומי שורות ורשימה של מספר הערכים לפחות 5 בכל שורה.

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
[16, 13, 14]
[2, 1, 2]
43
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
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 5:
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

[התרגיל הקודם](exercise_41.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_43.md)

</div>
