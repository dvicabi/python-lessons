<div dir="rtl">

# תרגיל 42: פעולת סינון ב

**נושא:** פונקציות עם רשימות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_41.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_43.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `filter_values(numbers,limit)` שמחזירה רשימה חדשה של ערכים לפחות `limit`, בסדר המקורי, בלי לשנות `numbers`.

- בדקו עם \[4, 7, 3, 6, 6\] וסף 4, עם סף 8 ועם רשימה ריקה.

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
[4, 7, 6, 6]
[]
[]
[4, 7, 3, 6, 6]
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

numbers = [4, 7, 3, 6, 6]
print(filter_values(numbers, 4))
print(filter_values(numbers, 8))
print(filter_values([], 4))
print(numbers)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_41.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_43.md)

</div>
