<div dir="rtl">

# תרגיל 17: תווית משתמש

**נושא:** משתנים ומחרוזות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שתי מחרוזות: שם משתמש וקוד מחלקה.

- צרו תגית המורכבת מהשם, @ והמחלקה.

- הדפיסו את התגית ואת אורך התגית באמצעות `len`.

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
Math
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Dana@Math
Length: 9
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
Al
IT
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Al@IT
Length: 5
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
username = input()
department = input()
tag = username + "@" + department
print(tag)
print("Length:", len(tag))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

</div>
