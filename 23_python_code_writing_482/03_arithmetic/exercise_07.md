<div dir="rtl">

# תרגיל 07: הרכב שטרות ומטבעות

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_06.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_08.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו סכום שלם לא שלילי.

- פרקו לכמה שיותר שטרות 20, מהשארית לכמה שיותר מטבעות 5, ומה שנותר יחידות.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
97
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
4 3 2
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
40
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2 0 0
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
amount = int(input())
notes = amount // 20
rest = amount % 20
coins = rest // 5
print(notes, coins, rest % 5)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_06.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_08.md)

</div>
