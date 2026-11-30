<div dir="rtl">

# תרגיל 39: ייצור ואריזה

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו חומר לא שלילי, חומר ליחידה חיובי וקיבולת ארגז חיובית.

- חשבו מוצרים שנוצרו וחומר שנותר, ארגזים מלאים ומוצרים שטרם נארזו.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
150
6
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
25 0
3 4
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
3
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
3 1
1 1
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
material = int(input())
per_item = int(input())
capacity = int(input())
made = material // per_item
print(made, material % per_item)
print(made // capacity, made % capacity)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

</div>
