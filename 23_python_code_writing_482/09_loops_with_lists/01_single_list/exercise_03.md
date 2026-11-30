<div dir="rtl">

# תרגיל 03: סינון וצבירה ג

**נושא:** לולאות עם רשימה אחת

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `numbers` = \[2, 11, 4, 8, 5, 2\].

- בנו רשימה חדשה של כל הערכים לפחות 6 בסדר המקורי, וחשבו את סכומם.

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
[11, 8]
2 19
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
numbers = [2, 11, 4, 8, 5, 2]
filtered = []
total = 0
for value in numbers:
    if value >= 6:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

</div>
