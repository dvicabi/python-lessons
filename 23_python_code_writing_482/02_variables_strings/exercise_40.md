<div dir="rtl">

# תרגיל 40: מזהה משני שמות

**נושא:** משתנים ומחרוזות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שתי מילים באורך לפחות 2 ומזהה כמחרוזת.

- חברו תו שני מכל מילה, מקף ומזהה.

- הדפיסו גם סכום אורכי המילים.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
Amit
Science
17
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
mc-17
11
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
rS-007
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
first = input()
second = input()
identity = input()
code = first[1] + second[1] + "-" + identity
print(code)
print(len(first) + len(second))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

</div>
