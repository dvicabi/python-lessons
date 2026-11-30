<div dir="rtl">

# תרגיל 25: מדידת חריגה: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו שני ערכי מדידה שלמים.

- ערך ראשון חוקי בין 0 ל-20, שני בין 0 ל-10.

- אם אחד אינו חוקי הדפיסו `INVALID`.

- אחרת חשבו ניקוד ראשון + 5 כפול השני, והציגו `ALERT` אם הניקוד גדול מ-30, אחרת `NORMAL`.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
20
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
ALERT 70
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
21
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
if a < 0 or a > 20 or b < 0 or b > 10:
    print("INVALID")
else:
    score = a + 5 * b
    if score > 30:
        print("ALERT", score)
    else:
        print("NORMAL", score)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

</div>
