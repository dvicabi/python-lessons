<div dir="rtl">

# תרגיל 33: דירוג אינדקסים יציב א

**נושא:** לולאות מקוננות על רשימות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- נתונה רשימה \[3, 8, 5, 2, 7, 8\].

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
[1, 5, 4, 2, 0, 3]
[8, 8, 7, 5, 3, 2]
[3, 8, 5, 2, 7, 8]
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
numbers = [3, 8, 5, 2, 7, 8]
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

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

</div>
