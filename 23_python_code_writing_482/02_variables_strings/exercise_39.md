<div dir="rtl">

# תרגיל 39: תווית דו צדדית

**נושא:** משתנים ומחרוזות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מילה באורך לפחות 2 ותו אחד.

- חברו תו ראשון, התו, המילה, התו ותו אחרון.

- הדפיסו גם אינדקס אחרון.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
Code
*
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
C*Code*e
3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
AB
-
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
A-AB-B
1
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
symbol = input()
last = len(word) - 1
label = word[0] + symbol + word + symbol + word[last]
print(label)
print(last)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

</div>
