<div dir="rtl">

# תרגיל 76: רקורסיה: סכום מותנה ברשימה ד

**נושא:** רקורסיה

**מקבץ:** אתגר

[התרגיל הקודם](exercise_75.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_77.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `sum_from(numbers,index,limit)` המחזירה סכום ערכים לפחות `limit` החל מאינדקס `index` ועד הסוף באמצעות רקורסיה, בלי חיתוך או לולאה.

- עצירה כאשר `index`==`len(numbers)`.

- בדקו על \[6, 11, 5, 10, 8\] מתחילת הרשימה ומאינדקס 2, ועל רשימה ריקה.

## הגבלות

רקורסיה עם תנאי עצירה; ללא לולאות בפתרון הפעולה.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
35
18
0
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
def sum_from(numbers, index, limit):
    if index == len(numbers):
        return 0
    total = 0
    if numbers[index] >= limit:
        total = numbers[index]
    return total + sum_from(numbers, index + 1, limit)

numbers = [6, 11, 5, 10, 8]
print(sum_from(numbers, 0, 6))
print(sum_from(numbers, 2, 6))
print(sum_from([], 0, 6))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_75.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_77.md)

</div>
