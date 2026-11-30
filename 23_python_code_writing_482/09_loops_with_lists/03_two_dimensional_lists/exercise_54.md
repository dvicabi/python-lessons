<div dir="rtl">

# תרגיל 54: אלכסונים ושינוי תאים ב

**נושא:** רשימות דו-ממדיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_53.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_55.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה מטריצה ריבועית \[\[6, 1, 9\], \[4, 3, 6\], \[3, 5, 6\]\].

- חשבו סכום אלכסון ראשי ומשני.

- בנו העתק עמוק שבו כל תא באחד האלכסונים גדל ב-3 פעם אחת בלבד (גם התא המרכזי).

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
15 15
[[9, 1, 12], [4, 6, 6], [6, 5, 9]]
[[6, 1, 9], [4, 3, 6], [3, 5, 6]]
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
            value += 3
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

[התרגיל הקודם](exercise_53.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_55.md)

</div>
