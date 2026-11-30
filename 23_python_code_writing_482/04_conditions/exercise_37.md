<div dir="rtl">

# תרגיל 37: בחירת תוכנית: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב, זמן זמין ושני מחירים.

- תוכנית `A` דורשת 10 דקות, `B` דורשת 20 דקות.

- התוכניות מעניקות ערך 5 ו-8 בהתאמה.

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
20
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 0 0 8
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
20
19
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A 10 9 5
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
9
10
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE 9 10 0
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
if price_b <= budget and 20 <= time:
    name = "B"
    budget -= price_b
    time -= 20
    value = 8
elif price_a <= budget and 10 <= time:
    name = "A"
    budget -= price_a
    time -= 10
    value = 5
print(name, budget, time, value)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

</div>
