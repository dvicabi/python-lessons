<div dir="rtl">

# תרגיל 17: שטח והיקף: קופה

**נושא:** פעולות חשבון

**מקבץ:** בינוני

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו אורך ורוחב חיוביים.

- הדפיסו שטח והיקף מלבן ואת שטח הריבוע שאורך צלעו כאורך המלבן.

- השתמשו ב-\*\* לחזקה.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
12
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Area: 84
Perimeter: 38
Square: 144
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Area: 25
Perimeter: 20
Square: 25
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
print("Area:", length * width)
print("Perimeter:", 2 * (length + width))
print("Square:", length ** 2)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

</div>
