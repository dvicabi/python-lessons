<div dir="rtl">

# תרגיל 35: דירוג אינדקסים יציב ג

**נושא:** לולאות מקוננות על רשימות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[2, 11, 4, 8, 5, 2\].

- צרו רשימת אינדקסים ממוינת לפי ערך יורד, ובשוויון לפי אינדקס עולה.

- אין למיין את הרשימה המקורית או להשתמש ב-`sort`/`sorted`.

- השתמשו בבחירה חוזרת של המועמד הגדול ביותר שטרם נבחר.

## הגבלות

רשימות ולולאות מקוננות; אין להשתמש במבני נתונים אחרים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[1, 3, 4, 2, 0, 5]
[11, 8, 5, 4, 2, 2]
[2, 11, 4, 8, 5, 2]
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
numbers = [2, 11, 4, 8, 5, 2]
ranking = []
for turn in range(len(numbers)):
    best = -1
    for i in range(len(numbers)):
        if i not in ranking and (best == -1 or numbers[i] > numbers[best]):
            best = i
    ranking.append(best)
ordered = []
for i in ranking:
    ordered.append(numbers[i])
print(ranking)
print(ordered)
print(numbers)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

</div>
