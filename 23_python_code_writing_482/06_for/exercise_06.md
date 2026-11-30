<div dir="rtl">

# תרגיל 06: סכום טווח: מעבדה

**נושא:** לולאות `for`

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי.

- חשבו סכום המספרים מ-1 עד `n` המתחלקים ב-2 וספרו אותם.

## הגבלות

השתמשו ב-`for` וב-`range` לפי הצורך; ללא `while`, רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
11
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
5 30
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
n = int(input())
total = 0
count = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        total += i
        count += 1
print(count, total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

</div>
