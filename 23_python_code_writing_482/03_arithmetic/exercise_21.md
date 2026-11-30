<div dir="rtl">

# תרגיל 21: פירוק מספר: קופה

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_20.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר בן שלוש ספרות (100–999).

- הדפיסו את ספרת המאות, העשרות והיחידות, ואת סכומן.

- אין להמיר למחרוזת.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
256
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
2 5 6
Sum: 13
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
909
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
9 0 9
Sum: 18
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
number = int(input())
hundreds = number // 100
rest = number % 100
tens = rest // 10
ones = rest % 10
print(hundreds, tens, ones)
print("Sum:", hundreds + tens + ones)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_20.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_22.md)

</div>
