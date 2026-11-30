<div dir="rtl">

# תרגיל 33: מסך סטטוס משולב: TRAIN

**נושא:** הדפסה ופלט

**מקבץ:** אתגר

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- בשורה אחת הדפיסו \[`TRAIN`\] 7-8 / `North`.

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
[TRAIN] 7-8 / North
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
print("[", "TRAIN", "] ", sep="", end="")
print(7, 8, sep="-", end=" / ")
print("North")
print("STATUS:", "OK")
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_32.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_34.md)

</div>
