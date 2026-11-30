<div dir="rtl">

# תרגיל 01: סינון וצבירה א

**נושא:** לולאות עם רשימה אחת

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו `numbers` = \[3, 8, 5, 2, 7, 8\].

- בנו רשימה חדשה של כל הערכים לפחות 4 בסדר המקורי, וחשבו את סכומם.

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
[8, 5, 7, 8]
4 28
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
numbers = [3, 8, 5, 2, 7, 8]
filtered = []
total = 0
for value in numbers:
    if value >= 4:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_02.md)

</div>
