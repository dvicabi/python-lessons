<div dir="rtl">

# תרגיל 20: מכפלה מצטברת: חניון

**נושא:** לולאות `for`

**מקבץ:** בינוני

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` בין 0 ל-8.

- חשבו מכפלת המספרים 1 עד `n`.

- לאחר כל כפל הדפיסו את `i` ואת המכפלה עד כה.

- בסוף הדפיסו גם מכפלה כפול 5.

## הגבלות

השתמשו ב-`for` וב-`range` לפי הצורך; ללא `while`, רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 1
2 2
3 6
4 24
5 120
FINAL 600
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
FINAL 5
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
product = 1
for i in range(1, n + 1):
    product *= i
    print(i, product)
print("FINAL", product * 5)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

</div>
