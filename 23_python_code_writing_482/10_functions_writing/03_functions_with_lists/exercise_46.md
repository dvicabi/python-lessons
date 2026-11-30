<div dir="rtl">

# תרגיל 46: עדכון במקום ב

**נושא:** פונקציות עם רשימות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_45.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_47.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `add_bonus(numbers,bonus)` שמגדילה כל איבר במיקום זוגי ב-`bonus` בתוך הרשימה שהתקבלה, ומחזירה מספר איברים ששונו.

- בדקו על \[4, 7, 3, 6, 6\] עם `bonus`=3.

- הדפיסו כמות ששונתה ואת הרשימה אחרי הקריאה.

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
3
[7, 7, 6, 6, 9]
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
def add_bonus(numbers, bonus):
    changed = 0
    for i in range(len(numbers)):
        if i % 2 == 0:
            numbers[i] += bonus
            changed += 1
    return changed

numbers = [4, 7, 3, 6, 6]
print(add_bonus(numbers, 3))
print(numbers)
print(add_bonus([], 3))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_45.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_47.md)

</div>
