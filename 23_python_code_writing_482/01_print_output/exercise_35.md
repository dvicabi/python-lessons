<div dir="rtl">

# תרגיל 35: מסך סטטוס משולב: FLIGHT

**נושא:** הדפסה ופלט

**מקבץ:** אתגר

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- בשורה אחת הדפיסו \[`FLIGHT`\] 24-25 / `West`.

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
[FLIGHT] 24-25 / West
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
print("[", "FLIGHT", "] ", sep="", end="")
print(24, 25, sep="-", end=" / ")
print("West")
print("STATUS:", "OK")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_34.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_36.md)

</div>
