<div dir="rtl">

# תרגיל 44: סיכום שורות ד

**נושא:** רשימות דו-ממדיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_43.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_45.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[7, 3, 12\], \[6, 1, 7\], \[5, 7, 7\]\].

- בנו רשימה של סכומי שורות ורשימה של מספר הערכים לפחות 7 בכל שורה.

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
[22, 14, 19]
[2, 1, 2]
55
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
sums = []
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 7:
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

[התרגיל הקודם](exercise_43.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_45.md)

</div>
