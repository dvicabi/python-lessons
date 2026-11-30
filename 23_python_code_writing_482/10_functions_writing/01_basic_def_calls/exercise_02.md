<div dir="rtl">

# תרגיל 02: פעולה שמדפיסה הודעה ב

**נושא:** פונקציות בסיסיות

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו פעולה בשם `show_status` שמקבלת שם ומספר יחידות.

- עליה להדפיס את השם, התווית `UNITS`: והכמות.

- קראו לפעולה עם "`A`",4 ועם "`B`",7.

- הפעולה אינה מחזירה תוצאה לשימוש.

## הגבלות

הגדרה, פרמטרים, `print` ו-`return`; ללא מחלקות או מבני נתונים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
A UNITS: 4
B UNITS: 7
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
def show_status(name, units):
    print(name, "UNITS:", units)

show_status("A", 4)
show_status("B", 7)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_01.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_03.md)

</div>
