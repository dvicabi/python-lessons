<div dir="rtl">

# תרגיל 45: עדכון במקום א

**נושא:** פונקציות עם רשימות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_44.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_46.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `add_bonus(numbers,bonus)` שמגדילה כל איבר במיקום זוגי ב-`bonus` בתוך הרשימה שהתקבלה, ומחזירה מספר איברים ששונו.

- בדקו על \[3, 5, 2, 4, 5\] עם `bonus`=2.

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
[5, 5, 4, 4, 7]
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

numbers = [3, 5, 2, 4, 5]
print(add_bonus(numbers, 2))
print(numbers)
print(add_bonus([], 2))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_44.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_46.md)

</div>
