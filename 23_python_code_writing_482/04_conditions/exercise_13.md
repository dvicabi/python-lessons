<div dir="rtl">

# תרגיל 13: הנחה לפי כמות: חנות

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_12.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_14.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחיר יחידה שלם חיובי וכמות לא שלילית.

- בכמות לפחות 10 הפחיתו 5 מסכום הקנייה הכולל, אך לעולם לא מתחת לאפס.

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
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
50 5 45
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
9
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
45 0 45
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
if qty >= 10:
    discount = 5
if discount > gross:
    discount = gross
print(gross, discount, gross - discount)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_12.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_14.md)

</div>
