<div dir="rtl">

# תרגיל 25: הסרת כפילויות ושכיחות א

**נושא:** לולאות מקוננות על רשימות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[3, 8, 5, 2, 7, 8\].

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
[3, 8, 5, 2, 7]
[1, 2, 1, 1, 1]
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

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

</div>
