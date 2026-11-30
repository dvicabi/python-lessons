<div dir="rtl">

# תרגיל 02: סינון וצבירה ב

**נושא:** לולאות עם רשימה אחת

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `numbers` = \[6, 1, 9, 4, 3, 6\].

- בנו רשימה חדשה של כל הערכים לפחות 5 בסדר המקורי, וחשבו את סכומם.

- הדפיסו את הרשימה, מספר איבריה וסכומה.

- בדקו גם רשימה ריקה.

## הגבלות

רשימות ולולאות, תנאים וחשבון.

ללא פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[6, 9, 6]
3 21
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
numbers = [6, 1, 9, 4, 3, 6]
filtered = []
total = 0
for value in numbers:
    if value >= 5:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

</div>
