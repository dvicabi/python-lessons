<div dir="rtl">

# תרגיל 33: השוואה בין רצפים: חנות

**נושא:** לולאות `for`

**מקבץ:** אתגר

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` חיובי ולאחריו `n` מספרים.

- ספרו כמה פעמים ערך עלה לפחות ב-3 ביחס לערך הקודם, כמה ירד וכמה נשאר שווה.

- העליות הקטנות מהסף אינן נספרות.

- הדפיסו את שלושת המונים.

## הגבלות

השתמשו ב-`for` וב-`range` לפי הצורך; ללא `while`, רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
5
10
13
14
14
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1 1 1
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 0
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
previous = 0
up = 0
down = 0
same = 0
for i in range(n):
    value = int(input())
    if i > 0:
        if value - previous >= 3:
            up += 1
        elif value < previous:
            down += 1
        elif value == previous:
            same += 1
    previous = value
print(up, down, same)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

</div>
