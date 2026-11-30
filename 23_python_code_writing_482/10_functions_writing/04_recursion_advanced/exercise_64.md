<div dir="rtl">

# תרגיל 64: רקורסיה: סכום סדרה ד

**נושא:** רקורסיה

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_63.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_65.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `recursive_sum(n)` שמחזירה סכום המספרים מ-1 עד `n` באמצעות רקורסיה בלבד, ללא לולאות.

- תנאי עצירה `n`=0 מחזיר 0.

- קראו עם 6,11 ו-0.

## הגבלות

רקורסיה עם תנאי עצירה; ללא לולאות בפתרון הפעולה.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
21
66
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
def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)

print(recursive_sum(6))
print(recursive_sum(11))
print(recursive_sum(0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_63.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_65.md)

</div>
