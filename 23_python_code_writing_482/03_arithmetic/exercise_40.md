<div dir="rtl">

# תרגיל 40: תכנון נסיעות

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מרחק הלוך חיובי, מספר נסיעות הלוך-חזור לא שלילי, צריכת דלק חיובית לכל קילומטר ומלאי מספיק.

- הדפיסו מרחק כולל, צריכה, יתרה ומספר נסיעות נוספות מלאות.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
34
2
1
200
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
136 136 64
0
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
0
2
40
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 40
1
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
distance = int(input())
trips = int(input())
rate = int(input())
fuel = int(input())
round_trip = distance * 2
used = round_trip * trips * rate
left = fuel - used
per_trip = round_trip * rate
print(round_trip * trips, used, left)
print(left // per_trip)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

</div>
