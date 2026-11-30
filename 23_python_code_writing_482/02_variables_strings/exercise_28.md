<div dir="rtl">

# תרגיל 28: מיקומי תווים

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מילה באורך לפחות 4.

- הדפיסו שני תווים אחרונים בסדר הפוך ושני ראשונים בסדר רגיל.

- בשורה הבאה אורך.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
Science
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
e c S c
7
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
ABCD
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
D C A B
4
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
word = input()
last = len(word) - 1
print(word[last], word[last - 1], word[0], word[1])
print(len(word))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

</div>
