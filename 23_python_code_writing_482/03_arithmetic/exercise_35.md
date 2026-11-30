<div dir="rtl">

# תרגיל 35: ארבעה ציונים

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו ארבעה ציונים.

- משקלים 1,2,3,4.

- הדפיסו סכום רגיל, ממוצע משוקלל מעוגל מטה ושארית.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
85
76
92
70
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
323
79 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
100
100
100
100
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
400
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
a = int(input())
b = int(input())
c = int(input())
d = int(input())
weighted = a + 2 * b + 3 * c + 4 * d
print(a + b + c + d)
print(weighted // 10, weighted % 10)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

</div>
