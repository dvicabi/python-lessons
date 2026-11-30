<div dir="rtl">

# תרגיל 24: החלפת ספרות חיצוניות

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר בן ארבע ספרות והחליפו את הראשונה והאחרונה בחשבון בלבד.

- הדפיסו מספר חדש וסכום הספרות שהוחלפו.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
3497
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
7493 10
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1000
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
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
n = int(input())
first = n // 1000
rest = n % 1000
middle = rest // 10
last = n % 10
result = last * 1000 + middle * 10 + first
print(result, first + last)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_23.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_25.md)

</div>
