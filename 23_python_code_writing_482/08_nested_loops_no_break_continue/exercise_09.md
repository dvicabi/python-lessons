<div dir="rtl">

# תרגיל 09: זוגות חוקיים א

**נושא:** לולאות מקוננות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` חיובי.

- מצאו את כל הזוגות `i`,`j` בתחום 1 עד `n` שבהם `i` קטן מ-`j` והסכום מתחלק ב-2.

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
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 3
2 4
COUNT 2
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
        if (i + j) % 2 == 0:
            print(i, j)
            count += 1
print("COUNT", count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

</div>
