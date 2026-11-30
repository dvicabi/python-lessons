<div dir="rtl">

# תרגיל 32: תקציב לשלוש הוצאות

**נושא:** פעולות חשבון

**מקבץ:** אתגר

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו תקציב ושלוש הוצאות לא שליליות שהתקציב מספיק להן.

- חשבו סך הוצאות, יתרה וחלוקת יתרה ל-4 כולל שארית.

## הגבלות

משתנים, קלט מספרי, חשבון ו-`print`; ללא תנאים, לולאות או רשימות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
100
34
9
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
47 53
13 1
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
10
2
3
5
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
10 0
0 0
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
budget = int(input())
a = int(input())
b = int(input())
c = int(input())
spent = a + b + c
left = budget - spent
print(spent, left)
print(left // 4, left % 4)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_31.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_33.md)

</div>
