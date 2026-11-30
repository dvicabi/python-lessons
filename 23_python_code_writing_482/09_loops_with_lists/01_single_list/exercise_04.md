<div dir="rtl">

# תרגיל 04: סינון וצבירה ד

**נושא:** לולאות עם רשימה אחת

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `numbers` = \[7, 3, 12, 6, 1, 7\].

- בנו רשימה חדשה של כל הערכים לפחות 7 בסדר המקורי, וחשבו את סכומם.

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
[7, 12, 7]
3 26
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
numbers = [7, 3, 12, 6, 1, 7]
filtered = []
total = 0
for value in numbers:
    if value >= 7:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

</div>
