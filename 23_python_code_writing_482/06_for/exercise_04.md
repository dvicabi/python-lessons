<div dir="rtl">

# תרגיל 04: טווח בכפולות: חניון

**נושא:** לולאות `for`

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי.

- הדפיסו את 5 כפול כל מספר מ-1 עד `n` באמצעות `for`.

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
5
10
15
20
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
    print(i * 5)
print("DONE")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

</div>
