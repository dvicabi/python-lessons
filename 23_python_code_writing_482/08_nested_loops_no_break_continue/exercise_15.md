<div dir="rtl">

# תרגיל 15: מספרים ראשוניים עד גבול ג

**נושא:** לולאות מקוננות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_14.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_16.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` שלם בין 2 ל-50.

- לכל מספר מ-2 עד `n`, ספרו מחלקים חיוביים בתחום 1 עד המספר.

- הדפיסו רק מספרים בעלי בדיוק שני מחלקים, כל אחד בשורה.

- בסוף הדפיסו סכום המספרים הראשוניים שגדולים או שווים ל-5.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
15
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2
3
5
7
11
13
TOTAL 36
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2
TOTAL 0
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
n = int(input())
total = 0
for value in range(2, n + 1):
    divisors = 0
    for d in range(1, value + 1):
        if value % d == 0:
            divisors += 1
    if divisors == 2:
        print(value)
        if value >= 5:
            total += value
print("TOTAL", total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_14.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_16.md)

</div>
