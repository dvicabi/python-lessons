<div dir="rtl">

# תרגיל 41: פעולת סינון א

**נושא:** פונקציות עם רשימות

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_42.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `filter_values(numbers,limit)` שמחזירה רשימה חדשה של ערכים לפחות `limit`, בסדר המקורי, בלי לשנות `numbers`.

- בדקו עם \[3, 5, 2, 4, 5\] וסף 3, עם סף 6 ועם רשימה ריקה.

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
[3, 5, 4, 5]
[]
[]
[3, 5, 2, 4, 5]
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

numbers = [3, 5, 2, 4, 5]
print(filter_values(numbers, 3))
print(filter_values(numbers, 6))
print(filter_values([], 3))
print(numbers)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_42.md)

</div>
