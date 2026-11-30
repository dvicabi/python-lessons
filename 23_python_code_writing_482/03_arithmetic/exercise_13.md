<div dir="rtl">

# תרגיל 13: זמן בדקות: קופה

**נושא:** פעולות חשבון

**מקבץ:** בינוני

[התרגיל הקודם](exercise_12.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_14.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר דקות לא שלילי.

- המירו לשעות מלאות ולדקות שנותרו.

- הדפיסו גם בדיקת שחזור של מספר הדקות המקורי.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
727
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
12 7
Check: 727
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
60
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 0
Check: 60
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
minutes = int(input())
hours = minutes // 60
left = minutes % 60
print(hours, left)
print("Check:", hours * 60 + left)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_12.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_14.md)

</div>
