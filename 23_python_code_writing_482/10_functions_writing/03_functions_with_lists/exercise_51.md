<div dir="rtl">

# תרגיל 51: ספירת מופעים באמצעות פעולות ג

**נושא:** פונקציות עם רשימות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_50.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_52.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `count_value(numbers,target)` שמחזירה מספר מופעים ללא `count`.

- כתבו `summarize(numbers)` שמחזירה רשימה של \[ערך,כמות מופעים\] עבור ערכים ייחודיים בסדר הופעה.

- חובה לקרוא ל-`count_value`.

- בדקו על \[5, 9, 5, 4, 9\] ורשימה ריקה.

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
[[5, 2], [9, 2], [4, 1]]
[]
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
def count_value(numbers, target):
    count = 0
    for value in numbers:
        if value == target:
            count += 1
    return count

def summarize(numbers):
    seen = []
    result = []
    for value in numbers:
        if value not in seen:
            seen.append(value)
            result.append([value, count_value(numbers, value)])
    return result

print(summarize([5, 9, 5, 4, 9]))
print(summarize([]))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_50.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_52.md)

</div>
