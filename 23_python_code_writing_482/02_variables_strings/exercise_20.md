<div dir="rtl">

# תרגיל 20: כתובת תחנה

**נושא:** משתנים ומחרוזות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו עיר, תחנה ומזהה.

- בנו עיר:תחנה#מזהה והדפיסו את אורך הכתובת והמזהה.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
Haifa
North
07
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Haifa:North#07
14 2
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
A
B
123
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A:B#123
7 3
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
city = input()
station = input()
code = input()
address = city + ":" + station + "#" + code
print(address)
print(len(address), len(code))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

</div>
