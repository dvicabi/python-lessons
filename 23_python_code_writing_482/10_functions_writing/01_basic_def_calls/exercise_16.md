<div dir="rtl">

# תרגיל 16: שימוש חוזר בשתי פעולות ד

**נושא:** פונקציות בסיסיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `unit_cost(qty)` שמחזירה `qty` כפול 5, ו-`order_total(qty,fee)` שקוראת ל-`unit_cost` ומוסיפה `fee`.

- קלטו כמות ודמי טיפול לא שליליים; הדפיסו מחיר יחידה מצטבר ומחיר כולל.

- אין לחשב כפל מחדש בפעולה השנייה.

## הגבלות

הגדרה, פרמטרים, `print` ו-`return`; ללא מחלקות או מבני נתונים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
6
11
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
30
41
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0
2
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
def unit_cost(qty):
    return qty * 5

def order_total(qty, fee):
    return unit_cost(qty) + fee

qty = int(input())
fee = int(input())
print(unit_cost(qty))
print(order_total(qty, fee))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

</div>
