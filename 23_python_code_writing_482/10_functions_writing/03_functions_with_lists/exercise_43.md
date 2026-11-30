<div dir="rtl">

# תרגיל 43: פעולת סינון ג

**נושא:** פונקציות עם רשימות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_42.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_44.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `filter_values(numbers,limit)` שמחזירה רשימה חדשה של ערכים לפחות `limit`, בסדר המקורי, בלי לשנות `numbers`.

- בדקו עם \[5, 9, 4, 8, 7\] וסף 5, עם סף 10 ועם רשימה ריקה.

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
[5, 9, 8, 7]
[]
[]
[5, 9, 4, 8, 7]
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

numbers = [5, 9, 4, 8, 7]
print(filter_values(numbers, 5))
print(filter_values(numbers, 10))
print(filter_values([], 5))
print(numbers)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_42.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_44.md)

</div>
