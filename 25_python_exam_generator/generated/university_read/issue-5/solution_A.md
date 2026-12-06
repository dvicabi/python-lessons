<div dir="rtl">

# פתרון אקדמיה · מבחן קריאת קוד · פעולות ואובייקטים · A

[חזרה למבחן](exam_A.md) | [כל המבחנים](../../README.md)

## שאלה 1: בדיקת סימטריה באמצעות גבולות (27 נקודות)

### הפלט המדויק

<div dir="ltr">

```text
True
```

</div>

### הסבר

בכל קריאה בודקים את שני הקצוות ומצמצמים את התחום.

תנאי הבסיס מופיע לפני הגישה לאינדקסים, ולכן גם טקסט ריק מטופל.

הזמן O(n), ומחסנית הקריאות O(n).

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 11 |
| מעקב נכון אחר מצב המשתנים | 8 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 3 |

**אימות:** passed

example

<div dir="ltr">

```python
assert result is True
```

</div>

boundaries

<div dir="ltr">

```python
assert is_mirror('', 0, -1) is True
assert is_mirror('x', 0, 0) is True
assert is_mirror('ab', 0, 1) is False
assert is_mirror('xabax', 1, 3) is True
```

</div>

---

## שאלה 2: רצף התראות ממושך (27 נקודות)

### הפלט המדויק

<div dir="ltr">

```text
5
```

</div>

### הסבר

current מתאר רק את הרצף שמסתיים במיקום הנוכחי.

longest שומר את השיא בכל הקידומת שכבר נסרקה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 11 |
| מעקב נכון אחר מצב המשתנים | 8 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 3 |

**אימות:** passed

example

<div dir="ltr">

```python
assert result == 5
assert readings == [12, 7, 8, 11, 10, 10, 12, 9]
```

</div>

edge_cases

<div dir="ltr">

```python
assert longest_alert([], 4) == 0
assert longest_alert([4, 4, 4], 4) == 3
assert longest_alert([2, 3], 4) == 0
assert longest_alert([4, 1, 4, 4], 4) == 2
```

</div>

---

## שאלה 3: תחום מותר כעצם (23 נקודות)

### הפלט המדויק

<div dir="ltr">

```text
19
```

</div>

### הסבר

העצם מחזיק את הגבולות, והמתודה מחשבת תוצאה בהתאם להם.

אין צורך לעדכן שום תכונה בעת הבדיקה.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 9 |
| מעקב נכון אחר מצב המשתנים | 7 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

**אימות:** passed

example

<div dir="ltr">

```python
assert result == 19
assert allowed.low == 19
assert allowed.high == 26
```

</div>

boundaries

<div dir="ltr">

```python
r = AllowedRange(2, 5)
assert r.clamp(2) == 2
assert r.clamp(5) == 5
assert r.clamp(3) == 3
assert r.clamp(9) == 5
assert AllowedRange(4, 4).clamp(0) == 4
```

</div>

---

## שאלה 4: איחוד כמויות בלי שינוי המקור (23 נקודות)

### הפלט המדויק

<div dir="ltr">

```text
{'pens': 11, 'pads': 1, 'clips': 11}
```

</div>

### הסבר

העתקה מפרידה את מילון התוצאה מהמקור.

מוצר קיים מצריך חיבור, ומוצר חדש מצריך הכנסה.

הערכים מספריים, ולכן העתקה רדודה מספיקה כאן.

### מחוון

| קריטריון | נקודות |
| --- | ---: |
| הפלט המדויק וסדר השורות | 9 |
| מעקב נכון אחר מצב המשתנים | 7 |
| הסבר זרימת הבקרה | 5 |
| דיוק ברווחים ובסוגי הערכים | 2 |

**אימות:** passed

example

<div dir="ltr">

```python
assert result == {'pens': 11, 'pads': 1, 'clips': 11}
assert current == {'pens': 7, 'pads': 1}
assert incoming == {'pens': 4, 'clips': 11}
assert result is not current
```

</div>

empty_and_overlap

<div dir="ltr">

```python
assert combine_stock({}, {}) == {}
assert combine_stock({'x': 0}, {'x': 2}) == {'x': 2}
assert combine_stock({}, {'a': 3}) == {'a': 3}
```

</div>

---

## הערות בקרה

דירוגי קושי וזמני פתרון הם הערכות הוראה; יש להתאים לכיתה לפני חלוקה

[חזרה למבחן](exam_A.md) | [כל המבחנים](../../README.md)

</div>
