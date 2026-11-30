<div dir="rtl">

# תרגיל 04: סדר פעולות

**נושא:** פעולות חשבון

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `a`,`b`,`c`.

- חשבו את (`a`+`b`)\*`c` ואת `a`+`b`\*`c`.

- הדפיסו את התוצאות ואת ההפרש.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
34
9
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
172 70
102
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
3
2
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
5 5
0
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
c = int(input())
x = (a + b) * c
y = a + b * c
print(x, y)
print(x - y)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_03.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_05.md)

</div>
