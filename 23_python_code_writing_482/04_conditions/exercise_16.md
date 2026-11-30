<div dir="rtl">

# תרגיל 16: הנחה לפי כמות: חניון

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחיר יחידה שלם חיובי וכמות לא שלילית.

- בכמות לפחות 8 הפחיתו 6 מסכום הקנייה הכולל, אך לעולם לא מתחת לאפס.

- הדפיסו ברוטו, הנחה בפועל ונטו.

## הגבלות

תנאים, משתנים, קלט וחשבון בלבד; ללא לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
5
8
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
40 6 34
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
35 0 35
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
price = int(input())
qty = int(input())
gross = price * qty
discount = 0
if qty >= 8:
    discount = 6
if discount > gross:
    discount = gross
print(gross, discount, gross - discount)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_15.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_17.md)

</div>
