<div dir="rtl">

# תרגיל 53: אלכסונים ושינוי תאים א

**נושא:** רשימות דו-ממדיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_52.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_54.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה ריבועית \[\[3, 8, 5\], \[2, 7, 8\], \[2, 4, 3\]\].

- חשבו סכום אלכסון ראשי ומשני.

- בנו העתק עמוק שבו כל תא באחד האלכסונים גדל ב-2 פעם אחת בלבד (גם התא המרכזי).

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
13 14
[[5, 8, 7], [2, 9, 8], [4, 4, 5]]
[[3, 8, 5], [2, 7, 8], [2, 4, 3]]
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
            value += 2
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

[התרגיל הקודם](exercise_52.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_54.md)

</div>
