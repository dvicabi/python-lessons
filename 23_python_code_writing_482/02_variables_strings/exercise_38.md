<div dir="rtl">

# תרגיל 38: קוד מחלקה ותלמיד

**נושא:** משתנים ומחרוזות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחלקה ושם באורך לפחות 2 וקוד כמחרוזת.

- חברו שני תווים ראשונים של מחלקה, נקודתיים, תו אחרון של שם וקוד.

- הדפיסו אורך.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
Python
Noam
17
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Py:m17
6
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
IT
Al
007
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
IT:l007
7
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
department = input()
name = input()
identity = input()
last = len(name) - 1
code = department[0] + department[1] + ":" + name[last] + identity
print(code)
print(len(code))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

</div>
