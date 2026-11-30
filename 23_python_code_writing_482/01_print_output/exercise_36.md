<div dir="rtl">

# תרגיל 36: מסך סטטוס משולב: FERRY

**נושא:** הדפסה ופלט

**מקבץ:** אתגר

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- בשורה אחת הדפיסו \[`FERRY`\] 35-36 / `South`.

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
[FERRY] 35-36 / South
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
print("[", "FERRY", "] ", sep="", end="")
print(35, 36, sep="-", end=" / ")
print("South")
print("STATUS:", "OK")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_35.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_37.md)

</div>
