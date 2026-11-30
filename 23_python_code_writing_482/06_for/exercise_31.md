<div dir="rtl">

# תרגיל 31: צבירת מלאי מוגבל: מחסן

**נושא:** לולאות `for`

**מקבץ:** אתגר

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` ומלאי התחלתי בין 0 ל-30.

- בכל אירוע קלטו שינוי שלם חיובי או שלילי.

- אם מצב חדש חורג מ-0 עד 30, דחו ללא שינוי.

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
12
30
18
-30
-1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NO 12
OK 30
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
    if proposed >= 0 and proposed <= 30:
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

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

</div>
