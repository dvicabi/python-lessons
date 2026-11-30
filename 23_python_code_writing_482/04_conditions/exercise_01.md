<div dir="rtl">

# תרגיל 01: בדיקת סף: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר שלם.

- אם הוא לפחות 10, הדפיסו `ACCEPT`; אחרת `DENIED`.

- לאחר ההחלטה הדפיסו את המרחק מהסף (הערך פחות 10).

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
10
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
9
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
if x >= 10:
    print("ACCEPT")
else:
    print("DENIED")
print("Gap:", x - 10)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

</div>
