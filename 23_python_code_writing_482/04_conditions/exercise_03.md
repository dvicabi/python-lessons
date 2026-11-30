<div dir="rtl">

# תרגיל 03: בדיקת סף: מחסן

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר שלם.

- אם הוא לפחות 12, הדפיסו `ACCEPT`; אחרת `DENIED`.

- לאחר ההחלטה הדפיסו את המרחק מהסף (הערך פחות 12).

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
12
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
ACCEPT
Gap: 0
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
11
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
DENIED
Gap: -1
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
x = int(input())
if x >= 12:
    print("ACCEPT")
else:
    print("DENIED")
print("Gap:", x - 12)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

</div>
