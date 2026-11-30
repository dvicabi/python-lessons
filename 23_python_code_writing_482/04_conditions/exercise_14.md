<div dir="rtl">

# תרגיל 14: הנחה לפי כמות: מעבדה

**נושא:** תנאים ופעולות לוגיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מחיר יחידה שלם חיובי וכמות לא שלילית.

- בכמות לפחות 6 הפחיתו 4 מסכום הקנייה הכולל, אך לעולם לא מתחת לאפס.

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
6
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
30 4 26
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
25 0 25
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
if qty >= 6:
    discount = 4
if discount > gross:
    discount = gross
print(gross, discount, gross - discount)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_13.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_15.md)

</div>
