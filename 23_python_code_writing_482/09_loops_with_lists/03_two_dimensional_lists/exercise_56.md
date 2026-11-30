<div dir="rtl">

# תרגיל 56: אלכסונים ושינוי תאים ד

**נושא:** רשימות דו-ממדיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_55.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_57.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה ריבועית \[\[7, 3, 12\], \[6, 1, 7\], \[5, 7, 7\]\].

- חשבו סכום אלכסון ראשי ומשני.

- בנו העתק עמוק שבו כל תא באחד האלכסונים גדל ב-5 פעם אחת בלבד (גם התא המרכזי).

- הדפיסו סכומים, המטריצה החדשה והמקור.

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
15 18
[[12, 3, 17], [6, 6, 7], [10, 7, 12]]
[[7, 3, 12], [6, 1, 7], [5, 7, 7]]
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
n = len(matrix)
main = 0
secondary = 0
result = []
for r in range(n):
    line = []
    for c in range(n):
        value = matrix[r][c]
        if r == c:
            main += value
        if r + c == n - 1:
            secondary += value
        if r == c or r + c == n - 1:
            value += 5
        line.append(value)
    result.append(line)
print(main, secondary)
print(result)
print(matrix)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_55.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_57.md)

</div>
