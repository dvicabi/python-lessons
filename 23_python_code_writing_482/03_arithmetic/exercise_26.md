<div dir="rtl">

# תרגיל 26: הקצאת שולחנות

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו אורחים לא שליליים וקיבולת שולחן חיובית.

- הדפיסו מספר שולחנות נדרשים, מספר מלאים ומושבים ריקים.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
81
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
21 20 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
6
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
guests = int(input())
cap = int(input())
rounded = guests + cap - 1
tables = rounded // cap
print(tables, guests // cap, tables * cap - guests)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

</div>
