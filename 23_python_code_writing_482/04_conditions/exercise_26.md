<div dir="rtl">

# תרגיל 26: מדידת חריגה: מעבדה

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שני ערכי מדידה שלמים.

- ערך ראשון חוקי בין 0 ל-15, שני בין 0 ל-6.

- אם אחד אינו חוקי הדפיסו `INVALID`.

- אחרת חשבו ניקוד ראשון + 4 כפול השני, והציגו `ALERT` אם הניקוד גדול מ-21, אחרת `NORMAL`.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
15
6
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
ALERT 39
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
16
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
INVALID
```

</div>

### דוגמה 3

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
NORMAL 0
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
a = int(input())
b = int(input())
if a < 0 or a > 15 or b < 0 or b > 6:
    print("INVALID")
else:
    score = a + 4 * b
    if score > 21:
        print("ALERT", score)
    else:
        print("NORMAL", score)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_25.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_27.md)

</div>
