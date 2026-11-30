<div dir="rtl">

# תרגיל 27: צופן קצוות

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שתי מילים באורך לפחות 2.

- חברו תו אחרון מהראשונה, תו ראשון מהשנייה, מקף ותו ראשון מהראשונה.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
Math
Code
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
hC-M
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
AB
XY
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
BX-A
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
last = len(first) - 1
code = first[last] + second[0] + "-" + first[0]
print(code)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

</div>
