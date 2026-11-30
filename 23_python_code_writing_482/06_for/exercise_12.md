<div dir="rtl">

# תרגיל 12: סכום משוקלל הפוך

**נושא:** לולאות `for`

**מקבץ:** בינוני

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי ואחריו `n` ערכים שלמים.

- הראשון מוכפל ב-`n`, השני ב-`n`-1 וכן הלאה עד משקל 1.

- הדפיסו סכום משוקלל וסכום ללא משקלים.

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
8
-5
6
18
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
47 27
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
raw = 0
for i in range(n):
    value = int(input())
    total += value * (n - i)
    raw += value
print(total, raw)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

</div>
