<div dir="rtl">

# תרגיל 03: ממוצע שלם

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שלושה מספרים לא שליליים.

- הדפיסו סכום, ממוצע מעוגל מטה ושארית חלוקה ל-3.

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
33
11 0
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
3
3
3
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
9
3 0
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
total = a + b + c
print(total)
print(total // 3, total % 3)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

</div>
