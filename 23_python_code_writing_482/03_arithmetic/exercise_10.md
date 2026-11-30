<div dir="rtl">

# תרגיל 10: שתי שורות בקופה

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחיר וכמות של שני מוצרים.

- הדפיסו עלות כל שורה וסך הקנייה.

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
5
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
76 10
86
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
0
7
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 7
7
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
p1 = int(input())
q1 = int(input())
p2 = int(input())
q2 = int(input())
a = p1 * q1
b = p2 * q2
print(a, b)
print(a + b)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

</div>
