<div dir="rtl">

# תרגיל 40: בחירת תוכנית: חניון

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב, זמן זמין ושני מחירים.

- תוכנית `A` דורשת 8 דקות, `B` דורשת 18 דקות.

- התוכניות מעניקות ערך 6 ו-11 בהתאמה.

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
18
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
B 0 0 11
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
20
17
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A 10 9 6
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
9
8
10
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE 9 8 0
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
if price_b <= budget and 18 <= time:
    name = "B"
    budget -= price_b
    time -= 18
    value = 11
elif price_a <= budget and 8 <= time:
    name = "A"
    budget -= price_a
    time -= 8
    value = 6
print(name, budget, time, value)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

</div>
