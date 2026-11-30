<div dir="rtl">

# תרגיל 38: דוח תפעולי: מעבדה

**נושא:** לולאות `for`

**מקבץ:** אתגר

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` ולאחריו זוגות: דרישה ומלאי נוכחי (לא שליליים).

- דרישה חוקית היא חיובית ועד 15, ומלאי מספיק.

- לכל זוג חוקי הדפיסו `OK` ויתרה; לשאר `NO`.

- חשבו סך יחידות שסופקו ושיא דרישה חוקית.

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
6
6
15
14
15
15
0
9
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
OK 0
NO
OK 0
NO
21 15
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
best = 0
for i in range(n):
    qty = int(input())
    stock = int(input())
    if qty > 0 and qty <= 15 and qty <= stock:
        total += qty
        if qty > best:
            best = qty
        print("OK", stock - qty)
    else:
        print("NO")
print(total, best)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

</div>
