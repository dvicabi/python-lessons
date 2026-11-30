<div dir="rtl">

# תרגיל 34: מסך סטטוס משולב: BUS

**נושא:** הדפסה ופלט

**מקבץ:** אתגר

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- בשורה אחת הדפיסו \[`BUS`\] 12-13 / `East`.

- בנו את השורה משלוש פקודות `print` לפחות, כולל `sep` ו-`end`.

- אחריה הדפיסו `STATUS`: `OK`.

## הגבלות

`print` בלבד, כולל `end` ו-`sep`; ללא משתנים, קלט, תנאים או לולאות.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
[BUS] 12-13 / East
STATUS: OK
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
print("[", "BUS", "] ", sep="", end="")
print(12, 13, sep="-", end=" / ")
print("East")
print("STATUS:", "OK")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_33.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_35.md)

</div>
