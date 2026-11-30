<div dir="rtl">

# תרגיל 33: תור טיפול: חנות

**נושא:** לולאות `while`

**מקבץ:** אתגר

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספר סבבים `n` ותור התחלתי לא שלילי.

- בכל סבב קלטו מספר מצטרפים לא שלילי, הוסיפו לתור וטפלו בעד 3 ממתינים (או כולם אם פחות).

- הדפיסו מטופלים ותור אחרי כל סבב.

- בסוף סך מטופלים ומאזן.

## הגבלות

השתמשו ב-`while` ובתנאים, לא ב-`for` או במבני נתונים.

סיום באמצעות תנאי הלולאה.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
4
2
4
0
6
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
3 3
3 0
3 3
3 1
Total: 12
Check: True
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
0
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0
Total: 0
Check: True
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
waiting = int(input())
initial = waiting
arrived = 0
served = 0
i = 0
while i < n:
    incoming = int(input())
    waiting += incoming
    arrived += incoming
    take = waiting
    if take > 3:
        take = 3
    waiting -= take
    served += take
    print(take, waiting)
    i += 1
print("Total:", served)
print("Check:", initial + arrived == served + waiting)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

</div>
