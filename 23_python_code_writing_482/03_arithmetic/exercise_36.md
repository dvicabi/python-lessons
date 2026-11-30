<div dir="rtl">

# תרגיל 36: אחוז הצלחה

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו הצלחות וניסיונות חיוביים, כאשר הצלחות אינן עולות על ניסיונות.

- הדפיסו אחוז שלם מעוגל מטה, שארית בחישוב וכישלונות.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
9
14
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
64 4
5
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0
5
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
success = int(input())
tries = int(input())
numerator = success * 100
print(numerator // tries, numerator % tries)
print(tries - success)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

</div>
