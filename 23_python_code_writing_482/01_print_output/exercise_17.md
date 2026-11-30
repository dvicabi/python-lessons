<div dir="rtl">

# תרגיל 17: דוח דו-שורי: TRAIN

**נושא:** הדפסה ופלט

**מקבץ:** בינוני

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הדפיסו `TRAIN` | `North` עם `sep` מותאם.

- בשורה השנייה הציגו `ID`=7 באמצעות שתי הדפסות עם `end` מתאים.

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
TRAIN | North
ID=7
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
print("TRAIN", "North", sep=" | ")
print("ID=", end="")
print(7)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_16.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_18.md)

</div>
