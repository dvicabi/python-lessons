<div dir="rtl">

# תרגיל 20: עיבוד עד סימן סיום: חניון

**נושא:** לולאות `while`

**מקבץ:** בינוני

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מספרים שלמים עד שמתקבל -1 (מובטח שיגיע).

- המספר -1 אינו חלק מהנתונים.

- ספרו ערכים לא שליליים וחברו רק את אלה שמתחלקים ב-5.

- הדפיסו מספר ערכים שנבדקו (כל הערכים לפני -1), כמות לא שליליים וסכום מתאים.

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
5
10
-2
1
0
-1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
5 4 15
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
-1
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
count = 0
nonnegative = 0
total = 0
value = int(input())
while value != -1:
    count += 1
    if value >= 0:
        nonnegative += 1
        if value % 5 == 0:
            total += value
    value = int(input())
print(count, nonnegative, total)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

</div>
