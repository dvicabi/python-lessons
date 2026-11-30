<div dir="rtl">

# תרגיל 44: פעולת סינון ד

**נושא:** פונקציות עם רשימות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_43.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_45.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `filter_values(numbers,limit)` שמחזירה רשימה חדשה של ערכים לפחות `limit`, בסדר המקורי, בלי לשנות `numbers`.

- בדקו עם \[6, 11, 5, 10, 8\] וסף 6, עם סף 12 ועם רשימה ריקה.

- הדפיסו גם את המקור.

## הגבלות

רשימות, לולאות ופונקציות; ללא מבני נתונים אחרים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[6, 11, 10, 8]
[]
[]
[6, 11, 5, 10, 8]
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
def filter_values(numbers, limit):
    result = []
    for value in numbers:
        if value >= limit:
            result.append(value)
    return result

numbers = [6, 11, 5, 10, 8]
print(filter_values(numbers, 6))
print(filter_values(numbers, 12))
print(filter_values([], 6))
print(numbers)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_43.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_45.md)

</div>
