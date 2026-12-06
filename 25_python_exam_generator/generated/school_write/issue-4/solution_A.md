<div dir="rtl">

# פתרון תיכון · מבחן כתיבת קוד · לולאות ורשימות · A

[חזרה למבחן](exam_A.md) | [כל המבחנים](../../README.md)

## שאלה 1: ספירה מצטברת ושינוי סימן (25 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
n = 7
total = 4
count = 0
for i in range(1, n + 1):
    if i >= 3:
        count += 1
        if count % 2 == 1:
            total += i
        else:
            total -= i
    if i % 3 == 0:
        total += count
print(total, count)
```

</div>

### הסבר

הסימן נקבע לפי מספר הערכים שעברו את הסף, לא לפי מיקומם.

התנאי השני נבדק גם כאשר הראשון לא התקיים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 5 |
| פתרון נכון ונימוק השיטה | 13 |
| טיפול במקרי קצה ובדיקות | 5 |
| בהירות ושמות משתנים | 2 |

**אימות:** passed

final state

<div dir="ltr">

```python
assert total == 14
assert count == 5
```

</div>

---

## שאלה 2: מונה בקרה לאחר עדכון (25 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
n = 5
total = 6
count = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        total += i
        if total % 3 == 0:
            count += 1
    else:
        total -= 1
    if total < 5:
        total += 5
print(total, count)
```

</div>

### הסבר

הבדיקה הפנימית משתמשת ב־total המעודכן.

הבדיקה השנייה עצמאית מהענף הראשון ולכן נבדקת בכל איטרציה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 5 |
| פתרון נכון ונימוק השיטה | 13 |
| טיפול במקרי קצה ובדיקות | 5 |
| בהירות ושמות משתנים | 2 |

**אימות:** passed

final state

<div dir="ltr">

```python
assert total == 9
assert count == 0
```

</div>

---

## שאלה 3: מונה בקרה לאחר עדכון (25 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
values = [-3, 8, 2, 7, 12, -4, 9]
total = 3
count = 0
for value in values:
    if value % 2 == 0:
        total += value
        if total % 3 == 0:
            count += 1
    else:
        total -= 1
    if total < 5:
        total += 5
print(total, count)
```

</div>

### הסבר

הבדיקה הפנימית משתמשת ב־total המעודכן.

הבדיקה השנייה עצמאית מהענף הראשון ולכן נבדקת בכל איטרציה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 5 |
| פתרון נכון ונימוק השיטה | 13 |
| טיפול במקרי קצה ובדיקות | 5 |
| בהירות ושמות משתנים | 2 |

**אימות:** passed

final state

<div dir="ltr">

```python
assert total == 23
assert count == 2
```

</div>

---

## שאלה 4: ספירה מצטברת ושינוי סימן (25 נקודות)

### קוד הפתרון

<div dir="ltr">

```python
values = [-5, -4, -1, 5, -5, 0, -1]
total = 2
count = 0
for value in values:
    if value >= 5:
        count += 1
        if count % 2 == 1:
            total += value
        else:
            total -= value
    if value % 3 == 0:
        total += count
print(total, count)
```

</div>

### הסבר

הסימן נקבע לפי מספר הערכים שעברו את הסף, לא לפי מיקומם.

התנאי השני נבדק גם כאשר הראשון לא התקיים.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הבנת הדרישות והקלט | 5 |
| פתרון נכון ונימוק השיטה | 13 |
| טיפול במקרי קצה ובדיקות | 5 |
| בהירות ושמות משתנים | 2 |

**אימות:** passed

final state

<div dir="ltr">

```python
assert total == 8
assert count == 1
```

</div>

---

## הערות בקרה

דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

[חזרה למבחן](exam_A.md) | [כל המבחנים](../../README.md)

</div>
