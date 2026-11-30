<div dir="rtl">

# תרגיל 11: הנחה לכל יחידה

**נושא:** פעולות חשבון

**מקבץ:** בינוני

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחיר, כמות והנחה לכל יחידה (לא עולה על המחיר).

- הדפיסו ברוטו, הנחה כוללת ונטו.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
25
6
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
150 12 138
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
0
3
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 0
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
price = int(input())
qty = int(input())
discount = int(input())
gross = price * qty
off = discount * qty
print(gross, off, gross - off)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

</div>
