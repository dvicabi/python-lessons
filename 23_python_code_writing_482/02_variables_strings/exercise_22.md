<div dir="rtl">

# תרגיל 22: שני פסי טעינה

**נושא:** משתנים ומחרוזות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_21.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_23.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו סימן אחד ומספר חזרות חיובי.

- הדפיסו פס באורך שנקלט ופס באורך כפול, עם אורך אחרי נקודתיים.

## הגבלות

משתנים, מחרוזות, `len`, אינדקסים, `input` והמרה בסיסית בלבד; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
*
3
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
***:3
******:6
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
+
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
+:1
++:2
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
symbol = input()
count = int(input())
first = symbol * count
second = symbol * (count * 2)
print(first, len(first), sep=":")
print(second, len(second), sep=":")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_21.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_23.md)

</div>
