<div dir="rtl">

# תרגיל 40: בחירת תוכנית משלושה משאבים ד

**נושא:** לולאות מקוננות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב `B` (0–20).

- סרקו את כל הכמויות `i`,`j`,`k` מ-0 עד 3 מכל מוצר.

- העלויות הן 5, 6 ו-11; הערכים הם 7, 11, 13.

- בחרו שילוב שאינו חורג מתקציב וממקסם ערך.

- בשוויון העדיפו עלות נמוכה; בשוויון מלא הראשון בסריקה.

- הדפיסו כמויות, ערך ועלות.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
30
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2 3 0
47 28
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 0
0 0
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
budget = int(input())
best_i = 0
best_j = 0
best_k = 0
best_value = 0
best_cost = 0
for i in range(4):
    for j in range(4):
        for k in range(4):
            cost = i * 5 + j * 6 + k * 11
            value = i * 7 + j * 11 + k * 13
            if cost <= budget:
                if value > best_value or (value == best_value and cost < best_cost):
                    best_i = i
                    best_j = j
                    best_k = k
                    best_value = value
                    best_cost = cost
print(best_i, best_j, best_k)
print(best_value, best_cost)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

</div>
