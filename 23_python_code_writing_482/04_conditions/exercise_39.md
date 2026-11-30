<div dir="rtl">

# תרגיל 39: בחירת תוכנית: מחסן

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב, זמן זמין ושני מחירים.

- תוכנית `A` דורשת 12 דקות, `B` דורשת 30 דקות.

- התוכניות מעניקות ערך 8 ו-12 בהתאמה.

- בחרו תוכנית אפשרית בעלת ערך גבוה יותר (`B` אם אפשרית, אחרת `A`); אם אף אחת לא אפשרית `NONE`.

- הדפיסו יתרת תקציב, יתרת זמן וערך שנבחר.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
20
30
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 0 0 12
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
20
29
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A 10 17 8
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
9
12
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE 9 12 0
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
budget = int(input())
time = int(input())
price_a = int(input())
price_b = int(input())
value = 0
name = "NONE"
if price_b <= budget and 30 <= time:
    name = "B"
    budget -= price_b
    time -= 30
    value = 12
elif price_a <= budget and 12 <= time:
    name = "A"
    budget -= price_a
    time -= 12
    value = 8
print(name, budget, time, value)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

</div>
