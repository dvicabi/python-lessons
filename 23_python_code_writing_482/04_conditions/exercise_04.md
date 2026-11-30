<div dir="rtl">

# תרגיל 04: בדיקת סף: חניון

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר שלם.

- אם הוא לפחות 8, הדפיסו `ACCEPT`; אחרת `DENIED`.

- לאחר ההחלטה הדפיסו את המרחק מהסף (הערך פחות 8).

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
8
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
7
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
if x >= 8:
    print("ACCEPT")
else:
    print("DENIED")
print("Gap:", x - 8)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

</div>
