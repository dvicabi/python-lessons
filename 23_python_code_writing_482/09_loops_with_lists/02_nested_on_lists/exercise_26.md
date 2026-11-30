<div dir="rtl">

# תרגיל 26: הסרת כפילויות ושכיחות ב

**נושא:** לולאות מקוננות על רשימות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[6, 1, 9, 4, 3, 6\].

- בנו רשימה של ערכים ייחודיים לפי סדר הופעה ראשון ורשימה מקבילה של מספר הפעמים שכל ערך מופיע.

- השתמשו בלולאות וברשימות בלבד; ללא `set` או `count`.

## הגבלות

רשימות ולולאות מקוננות; אין להשתמש במבני נתונים אחרים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[6, 1, 9, 4, 3]
[2, 1, 1, 1, 1]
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
unique = []
counts = []
for value in numbers:
    if value not in unique:
        unique.append(value)
        count = 0
        for candidate in numbers:
            if candidate == value:
                count += 1
        counts.append(count)
print(unique)
print(counts)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

</div>
