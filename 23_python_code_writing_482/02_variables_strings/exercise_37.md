<div dir="rtl">

# תרגיל 37: תעודת זיהוי מורכבת

**נושא:** משתנים ומחרוזות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שם באורך לפחות 2, קורס באורך לפחות 2 ומספר מזהה כמחרוזת.

- צרו קוד מהתו הראשון של השם, התו האחרון של הקורס, מקף והמזהה.

- הדפיסו גם את שם הקורס, שם התלמיד והאורך הכולל של הקוד.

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
15
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Code: Dh-15
Math Dana 5
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
Or
CS
007
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Code: OS-007
CS Or 6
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
course = input()
identity = input()
last = len(course) - 1
code = name[0] + course[last] + "-" + identity
print("Code:", code)
print(course, name, len(code))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

</div>
