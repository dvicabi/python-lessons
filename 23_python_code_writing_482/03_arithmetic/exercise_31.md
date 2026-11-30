<div dir="rtl">

# תרגיל 31: חיסכון ליעד

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו חיסכון התחלתי, הפקדה חודשית חיובית, מספר חודשים ויעד שאינו קטן מהסכום הסופי.

- הדפיסו חיסכון, סכום חסר וחודשים נוספים (עיגול כלפי מעלה).

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
25
6
2
50
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
37 13 3
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
5
2
10
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
10 0 0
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
monthly = int(input())
months = int(input())
target = int(input())
total = initial + monthly * months
left = target - total
rounded = left + monthly - 1
print(total, left, rounded // monthly)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

</div>
