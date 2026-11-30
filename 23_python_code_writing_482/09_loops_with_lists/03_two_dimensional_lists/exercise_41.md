<div dir="rtl">

# תרגיל 41: סיכום שורות א

**נושא:** רשימות דו-ממדיות

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_42.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה \[\[3, 8, 5\], \[2, 7, 8\], \[2, 4, 3\]\].

- בנו רשימה של סכומי שורות ורשימה של מספר הערכים לפחות 4 בכל שורה.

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
[16, 17, 9]
[2, 2, 1]
42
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
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 4:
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

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_42.md)

</div>
