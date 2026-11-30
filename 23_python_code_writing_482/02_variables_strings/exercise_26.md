<div dir="rtl">

# תרגיל 26: תו אמצעי

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מילה באורך אי זוגי ולפחות 3.

- הדפיסו תו אמצעי ואינדקס אמצע.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
PythonX
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
h 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
ABCDE
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
C 2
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
length = len(word)
mid = length // 2
print(word[mid], mid)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

</div>
