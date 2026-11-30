<div dir="rtl">

# תרגיל 09: סכום משוקלל: חנות

**נושא:** לולאות `for`

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי ולאחריו `n` מספרים.

- למספר במיקום 1 משקל 1, במיקום 2 משקל 2 וכן הלאה.

- חשבו סכום משוקלל; אם ערך שלילי, החליפו אותו ב-0 בחישוב בלבד.

- הדפיסו גם כמה ערכים שונו.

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
10
-3
5
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
105 1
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
changed = 0
for i in range(1, n + 1):
    value = int(input())
    if value < 0:
        value = 0
        changed += 1
    total += value * i
print(total, changed)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

</div>
