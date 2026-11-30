<div dir="rtl">

# תרגיל 25: עיגול חבילות: קופה

**נושא:** פעולות חשבון

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר פריטים לא שלילי וקיבולת חיובית.

- חשבו כמה חבילות דרושות כולל חבילה חלקית באמצעות חלוקה שלמה בלבד, ואת מספר המקומות הפנויים בכל החבילות יחד.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
87
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Packs: 13
Empty: 4
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
84
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
Packs: 12
Empty: 0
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
items = int(input())
capacity = int(input())
rounded = items + capacity - 1
packs = rounded // capacity
print("Packs:", packs)
print("Empty:", packs * capacity - items)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

</div>
