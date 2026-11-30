<div dir="rtl">

# תרגיל 27: סיווג מדידות: מחסן

**נושא:** לולאות `for`

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` ולאחריו `n` מדידות.

- ספרו `LOW` מתחת 12, `OK` בין 12 ל-30 כולל, `HIGH` מעל 30.

- הדפיסו את שלושת המונים ואת בדיקת סכומם.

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
11
12
30
31
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2 2 1
True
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
0 0 0
True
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
a = 0
b = 0
c = 0
for i in range(n):
    value = int(input())
    if value < 12:
        a += 1
    elif value <= 30:
        b += 1
    else:
        c += 1
print(a, b, c)
print(a + b + c == n)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

</div>
