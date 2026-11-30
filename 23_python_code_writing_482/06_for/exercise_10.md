<div dir="rtl">

# תרגיל 10: סכום משוקלל לפי זוגיות

**נושא:** לולאות `for`

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` לא שלילי ואחריו `n` מספרים שלמים.

- ערך באינדקס זוגי מקבל משקל 2, באי-זוגי משקל 3.

- חשבו סכום משוקלל ומספר איברים שמשקלם 3.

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
6
-2
4
15
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
59 2
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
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
total = 0
count = 0
for i in range(n):
    value = int(input())
    if i % 2 == 0:
        total += value * 2
    else:
        total += value * 3
        count += 1
print(total, count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

</div>
