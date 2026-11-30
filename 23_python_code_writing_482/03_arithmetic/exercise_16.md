<div dir="rtl">

# תרגיל 16: שעון משמרת

**נושא:** פעולות חשבון

**מקבץ:** בינוני

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שעת התחלה (0 עד 23) ומשך לא שלילי בשעות.

- חשבו שעת סיום ומספר מעברי יום.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
22
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
3 1
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
48
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 2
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
start = int(input())
duration = int(input())
end_hour = start + duration
print(end_hour % 24, end_hour // 24)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

</div>
