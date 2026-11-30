<div dir="rtl">

# תרגיל 11: זוגות חוקיים ג

**נושא:** לולאות מקוננות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` חיובי.

- מצאו את כל הזוגות `i`,`j` בתחום 1 עד `n` שבהם `i` קטן מ-`j` והסכום מתחלק ב-4.

- הדפיסו כל זוג וספרו את הזוגות.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
6
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 3
2 6
3 5
COUNT 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
COUNT 0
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
count = 0
for i in range(1, n + 1):
    for j in range(i + 1, n + 1):
        if (i + j) % 4 == 0:
            print(i, j)
            count += 1
print("COUNT", count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

</div>
