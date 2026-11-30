<div dir="rtl">

# תרגיל 27: תכנון אוטובוסים קטנים

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו נוסעים, כמות אוטובוסים גדולים מלאים (40 בכל אחד) וקיבולת אוטובוס קטן חיובית.

- מובטח מספיק נוסעים לגדולים.

- הדפיסו נוסעים שנותרו, כמות קטנים נדרשת ומושבים ריקים.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
125
2
12
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
45 4 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
80
2
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 0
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
people = int(input())
big = int(input())
small_cap = int(input())
left = people - big * 40
rounded = left + small_cap - 1
small = rounded // small_cap
print(left, small, small * small_cap - left)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_26.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_28.md)

</div>
