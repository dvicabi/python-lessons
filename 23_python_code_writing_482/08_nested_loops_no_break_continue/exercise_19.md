<div dir="rtl">

# תרגיל 19: מדידות לפי משמרת ג

**נושא:** לולאות מקוננות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר משמרות ומספר מדידות לכל משמרת, ואחריהם את כל המדידות (שלמים).

- בכל משמרת הדפיסו מספר ערכים לפחות 5 ואת סכומם.

- בסוף הדפיסו מספר משמרות שבהן היו לפחות 4 ערכים מתאימים.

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
4
5
6
7
8
4
3
2
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 4 26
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
        if value >= 5:
            hits += 1
            total += value
    print(i, hits, total)
    if hits >= 4:
        qualified += 1
print("QUALIFIED", qualified)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

</div>
