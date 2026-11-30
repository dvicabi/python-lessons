<div dir="rtl">

# תרגיל 28: דפים וחבילות

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר עמודים לא שלילי וקיבולת חבילת דפים חיובית.

- הדפיסו מספר דפים בהדפסה דו-צדדית, חבילות נדרשות ודפים פנויים.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
69
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
35 4 5
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
20
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
10 2 0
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
pages = int(input())
cap = int(input())
rounded = pages + 1
sheets = rounded // 2
rounded = sheets + cap - 1
packs = rounded // cap
print(sheets, packs, packs * cap - sheets)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_27.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_29.md)

</div>
