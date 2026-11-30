<div dir="rtl">

# תרגיל 17: מדידות לפי משמרת א

**נושא:** לולאות מקוננות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר משמרות ומספר מדידות לכל משמרת, ואחריהם את כל המדידות (שלמים).

- בכל משמרת הדפיסו מספר ערכים לפחות 3 ואת סכומם.

- בסוף הדפיסו מספר משמרות שבהן היו לפחות 2 ערכים מתאימים.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
2
2
3
4
2
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 2 7
1 0 0
QUALIFIED 1
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 0
QUALIFIED 0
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
shifts = int(input())
count = int(input())
qualified = 0
for i in range(shifts):
    hits = 0
    total = 0
    for j in range(count):
        value = int(input())
        if value >= 3:
            hits += 1
            total += value
    print(i, hits, total)
    if hits >= 2:
        qualified += 1
print("QUALIFIED", qualified)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

</div>
