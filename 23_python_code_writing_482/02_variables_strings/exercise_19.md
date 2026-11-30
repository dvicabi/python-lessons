<div dir="rtl">

# תרגיל 19: תגית בסוגריים

**נושא:** משתנים ומחרוזות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שם וקוד.

- בנו תגית בצורה \[קוד\] שם והדפיסו אותה ואת אורכה.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
Dana
09
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
[09] Dana
9
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
Al
X
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
[X] Al
6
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
name = input()
code = input()
tag = "[" + code + "] " + name
print(tag)
print(len(tag))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

</div>
