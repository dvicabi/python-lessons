<div dir="rtl">

# תרגיל 11: סכום משוקלל לפי סף

**נושא:** לולאות `for`

**מקבץ:** בינוני

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי ואחריו `n` ערכים.

- ערך לפחות 12 מוכפל ב-2 ומתווסף לסכום; כל ערך אחר מתווסף כמות שהוא.

- הדפיסו סכום וכמה ערכים קיבלו משקל כפול.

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
12
-4
8
30
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
88 2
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
boosted = 0
for i in range(n):
    value = int(input())
    if value >= 12:
        total += 2 * value
        boosted += 1
    else:
        total += value
print(total, boosted)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

</div>
