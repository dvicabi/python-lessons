<div dir="rtl">

# תרגיל 01: אתגר גמר: חיפוש הרכב עודף

**נושא:** אתגרי בונוס בלולאות מקוננות

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו סכום עודף לא שלילי ומלאי מטבעות בערכים 1, 2 ו-5.

- מצאו הרכב מדויק המשתמש במספר מטבעות מינימלי (בשוויון הראשון בסריקה).

- סרקו את כל הכמויות האפשריות עד מלאי כל סוג באמצעות שלוש לולאות.

- הדפיסו `NONE` כשאין פתרון, אחרת כמויות מכל סוג ומספר מטבעות.

- גם עודף אפס חוקי.

## הגבלות

לולאות מקוננות, תנאים וחשבון; ללא רשימות, פונקציות או יציאה מוקדמת.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
6
0
3
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 3 0 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
0
3
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
0
0
0
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 0 0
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
due = int(input())
stock1 = int(input())
stock2 = int(input())
stock5 = int(input())
best = -1
best1 = 0
best2 = 0
best5 = 0
for a in range(stock1 + 1):
    for b in range(stock2 + 1):
        for c in range(stock5 + 1):
            if a + b * 2 + c * 5 == due:
                count = a + b + c
                if best == -1 or count < best:
                    best = count
                    best1 = a
                    best2 = b
                    best5 = c
if best == -1:
    print("NONE")
else:
    print(best1, best2, best5, best)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

</div>
