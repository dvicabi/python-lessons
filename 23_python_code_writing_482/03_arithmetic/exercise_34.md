<div dir="rtl">

# תרגיל 34: ציון בשני משקלים

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו ציון מבחן ועבודות.

- משקל מבחן 7, עבודות 3.

- הדפיסו סכום משוקלל, ציון מעוגל מטה ושארית.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
89
74
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
845
84 5
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
100
100
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1000
100 0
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
exam = int(input())
work = int(input())
weighted = exam * 7 + work * 3
print(weighted)
print(weighted // 10, weighted % 10)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

</div>
