<div dir="rtl">

# תרגיל 19: דוח דו-שורי: FLIGHT

**נושא:** הדפסה ופלט

**מקבץ:** בינוני

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הדפיסו `FLIGHT` | `West` עם `sep` מותאם.

- בשורה השנייה הציגו `ID`=24 באמצעות שתי הדפסות עם `end` מתאים.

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
FLIGHT | West
ID=24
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
print("FLIGHT", "West", sep=" | ")
print("ID=", end="")
print(24)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

</div>
