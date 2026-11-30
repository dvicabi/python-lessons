<div dir="rtl">

# תרגיל 05: חלוקה לארגזים: קופה

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_04.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_06.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר יחידות לא שלילי וקיבולת ארגז חיובית.

- הדפיסו מספר ארגזים מלאים ושארית יחידות, באמצעות // ו-%.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
87
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Full: 12
Left: 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
84
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Full: 12
Left: 0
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
units = int(input())
capacity = int(input())
print("Full:", units // capacity)
print("Left:", units % capacity)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_04.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_06.md)

</div>
