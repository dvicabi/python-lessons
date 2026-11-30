<div dir="rtl">

# תרגיל 25: סריקה במרחב תלת-ממדי א

**נושא:** לולאות מקוננות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` (1–5).

- סרקו `i`,`j`,`k` בתחום 0 עד `n`-1 באמצעות שלוש לולאות.

- הדפיסו את השלשות שבהן `i`+`j`+`k` מתחלק ב-2 וגם `i` קטן מ-`k`.

- בסוף הדפיסו כמות.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
3
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 2
0 1 1
0 2 2
1 1 2
COUNT 4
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
for i in range(n):
    for j in range(n):
        for k in range(n):
            if (i + j + k) % 2 == 0 and i < k:
                print(i, j, k)
                count += 1
print("COUNT", count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

</div>
