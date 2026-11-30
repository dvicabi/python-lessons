<div dir="rtl">

# תרגיל 06: חלוקת מדבקות

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו כמות מדבקות לא שלילית ומספר תלמידים חיובי.

- הדפיסו כמות שווה לתלמיד, שארית וכמות שחולקה בפועל.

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
20 1
80
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
3
8
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 3
0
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
stickers = int(input())
students = int(input())
each = stickers // students
print(each, stickers % students)
print(each * students)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_05.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_07.md)

</div>
