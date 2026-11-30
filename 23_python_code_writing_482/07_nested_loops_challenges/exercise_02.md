<div dir="rtl">

# תרגיל 02: אתגר גמר: תכנון ייצור שלוש חלופות

**נושא:** אתגרי בונוס בלולאות מקוננות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מלאי חומר `A` ו-`B` ושעות פנויות, כולם שלמים לא שליליים.

- שלושה מוצרים צורכים בהתאמה (2,1,2), (1,3,1), (3,2,3) יחידות `A`,`B`,שעות ומניבים ערך 5,7,9.

- ניתן לייצר 0–4 מכל מוצר.

- מצאו הרכב חוקי בעל ערך מרבי; בשוויון העדיפו פחות שעות ואז ראשון בסריקה.

- הדפיסו כמויות, ערך ושעות.

## הגבלות

לולאות מקוננות, תנאים וחשבון; ללא רשימות, פונקציות או יציאה מוקדמת.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
9
7
8
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2 1 1
26 8
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
0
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
stock_a = int(input())
stock_b = int(input())
time = int(input())
best_a = 0
best_b = 0
best_c = 0
best_value = 0
best_time = 0
for a in range(5):
    for b in range(5):
        for c in range(5):
            need_a = a * 2 + b + c * 3
            need_b = a + b * 3 + c * 2
            hours = a * 2 + b + c * 3
            value = a * 5 + b * 7 + c * 9
            if need_a <= stock_a and need_b <= stock_b and hours <= time:
                if value > best_value or (value == best_value and hours < best_time):
                    best_a = a
                    best_b = b
                    best_c = c
                    best_value = value
                    best_time = hours
print(best_a, best_b, best_c)
print(best_value, best_time)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md)

</div>
