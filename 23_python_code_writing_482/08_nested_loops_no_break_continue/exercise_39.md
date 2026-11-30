<div dir="rtl">

# תרגיל 39: בחירת תוכנית משלושה משאבים ג

**נושא:** לולאות מקוננות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב `B` (0–20).

- סרקו את כל הכמויות `i`,`j`,`k` מ-0 עד 3 מכל מוצר.

- העלויות הן 4, 5 ו-9; הערכים הם 6, 9, 11.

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
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 3 0
33 19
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
            cost = i * 4 + j * 5 + k * 9
            value = i * 6 + j * 9 + k * 11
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

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

</div>
