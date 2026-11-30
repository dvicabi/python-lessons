<div dir="rtl">

# תרגיל 18: שטח מסגרת

**נושא:** פעולות חשבון

**מקבץ:** בינוני

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו אורך ורוחב חיוביים ורוחב מסגרת לא שלילי.

- חשבו שטח פנימי, שטח כולל ושטח המסגרת.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
19
4
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
76 184 108
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
5
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
25 25 0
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
length = int(input())
width = int(input())
border = int(input())
inside = length * width
outside = (length + border * 2) * (width + border * 2)
print(inside, outside, outside - inside)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_17.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_19.md)

</div>
