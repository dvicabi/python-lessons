<div dir="rtl">

# תרגיל 55: אלכסונים ושינוי תאים ג

**נושא:** רשימות דו-ממדיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_54.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_56.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה ריבועית \[\[2, 11, 4\], \[8, 5, 2\], \[4, 6, 2\]\].

- חשבו סכום אלכסון ראשי ומשני.

- בנו העתק עמוק שבו כל תא באחד האלכסונים גדל ב-4 פעם אחת בלבד (גם התא המרכזי).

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
9 13
[[6, 11, 8], [8, 9, 2], [8, 6, 6]]
[[2, 11, 4], [8, 5, 2], [4, 6, 2]]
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
            value += 4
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

[התרגיל הקודם](exercise_54.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_56.md)

</div>
