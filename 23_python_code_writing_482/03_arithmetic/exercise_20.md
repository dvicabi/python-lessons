<div dir="rtl">

# תרגיל 20: הגדלת ריבוע

**נושא:** פעולות חשבון

**מקבץ:** בינוני

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו צלע חיובית ותוספת לא שלילית.

- הדפיסו שטח לפני ואחרי ואת ההפרש.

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
4
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
1156 1444 288
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
5
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
25 25 0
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
side = int(input())
extra = int(input())
old_area = side ** 2
next_area = (side + extra) ** 2
print(old_area, next_area, next_area - old_area)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_19.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_21.md)

</div>
