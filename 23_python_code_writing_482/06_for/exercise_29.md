<div dir="rtl">

# תרגיל 29: צבירת מלאי מוגבל: חנות

**נושא:** לולאות `for`

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` ומלאי התחלתי בין 0 ל-20.

- בכל אירוע קלטו שינוי שלם חיובי או שלילי.

- אם מצב חדש חורג מ-0 עד 20, דחו ללא שינוי.

- אחרת עדכנו.

- הציגו כל מצב ומספר דחיות בסוף.

## הגבלות

השתמשו ב-`for` וב-`range` לפי הצורך; ללא `while`, רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
4
10
20
10
-20
-1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NO 10
OK 20
OK 0
NO 0
2 0
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0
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
n = int(input())
stock = int(input())
denied = 0
for i in range(n):
    change = int(input())
    proposed = stock + change
    if proposed >= 0 and proposed <= 20:
        stock = proposed
        print("OK", stock)
    else:
        denied += 1
        print("NO", stock)
print(denied, stock)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_28.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_30.md)

</div>
