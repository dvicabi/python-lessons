<div dir="rtl">

# תרגיל 38: מאזן מחסן

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו מלאי התחלתי, שתי כניסות ושתי יציאות לא שליליות.

- מלאי מספיק.

- הדפיסו סך כניסות, יציאות, מלאי לפני יציאות, מלאי סופי ושחזור מלאי התחלתי.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
19
4
5
3
2
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
9 5 28
23 19
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
0
0
3
7
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 10 10
0 10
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
initial = int(input())
a = int(input())
b = int(input())
c = int(input())
d = int(input())
incoming = a + b
outgoing = c + d
stock = initial + incoming
print(incoming, outgoing, stock)
stock -= outgoing
print(stock, stock + outgoing - incoming)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

</div>
