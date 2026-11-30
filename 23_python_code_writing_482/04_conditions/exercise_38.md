<div dir="rtl">

# תרגיל 38: בחירת תוכנית: מעבדה

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב, זמן זמין ושני מחירים.

- תוכנית `A` דורשת 6 דקות, `B` דורשת 15 דקות.

- התוכניות מעניקות ערך 4 ו-6 בהתאמה.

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
15
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 0 0 6
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
20
14
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A 10 8 4
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
9
6
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE 9 6 0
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
if price_b <= budget and 15 <= time:
    name = "B"
    budget -= price_b
    time -= 15
    value = 6
elif price_a <= budget and 6 <= time:
    name = "A"
    budget -= price_a
    time -= 6
    value = 4
print(name, budget, time, value)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

</div>
