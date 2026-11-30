<div dir="rtl">

# תרגיל 01: טווח בכפולות: חנות

**נושא:** לולאות `for`

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי.

- הדפיסו את 3 כפול כל מספר מ-1 עד `n` באמצעות `for`.

- בסוף הדפיסו `DONE`.

## הגבלות

השתמשו ב-`for` וב-`range` לפי הצורך; ללא `while`, רשימות או פונקציות שהגדרתם.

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
3
6
9
12
DONE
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
DONE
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
for i in range(1, n + 1):
    print(i * 3)
print("DONE")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

</div>
