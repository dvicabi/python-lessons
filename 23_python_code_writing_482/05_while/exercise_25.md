<div dir="rtl">

# תרגיל 25: מלאי מתכלה: חנות

**נושא:** לולאות `while`

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מלאי ראשוני לא שלילי ומספר בקשות `n` לא שלילי.

- כל בקשה היא כמות חיובית.

- אשרו אם יש מספיק מלאי והכמות לכל היותר 20.

- דחו בקשה בלי להפחית מלאי.

- השתמשו ב-`while`.

- הדפיסו `OK`/`DENIED` ומלאי בכל בקשה, ובסוף מספר אישורים.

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
30
4
21
20
11
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
DENIED 30
OK 10
DENIED 10
OK 0
Accepted: 2
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
1
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
DENIED 0
Accepted: 0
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
stock = int(input())
n = int(input())
i = 0
ok = 0
while i < n:
    qty = int(input())
    if qty <= stock and qty <= 20:
        stock -= qty
        ok += 1
        print("OK", stock)
    else:
        print("DENIED", stock)
    i += 1
print("Accepted:", ok)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_24.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_26.md)

</div>
