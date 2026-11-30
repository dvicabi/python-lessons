<div dir="rtl">

# תרגיל 18: כתובת פנימית

**נושא:** משתנים ומחרוזות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחלקה ושם.

- חברו אותם באמצעות / והדפיסו את הכתובת ואת אורך כל חלק.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
IT
Noam
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
IT/Noam
2 4
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
A
B
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A/B
1 1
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
print(department + "/" + name)
print(len(department), len(name))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

</div>
