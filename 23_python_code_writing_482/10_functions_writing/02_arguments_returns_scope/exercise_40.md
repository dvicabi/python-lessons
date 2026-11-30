<div dir="rtl">

# תרגיל 40: סגירה פנימית ו-nonlocal ד

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** אתגר

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `make_counter(start)` המגדירה משתנה מקומי `current` ומחזירה פעולה פנימית `add(amount)`.

- הפעולה הפנימית מעדכנת את `current` באמצעות `nonlocal` ומחזירה אותו.

- צרו שני מונים נפרדים שמתחילים ב-6,11.

- הוסיפו 5 לראשון, 6 לשני, ואז 11 לראשון; הדפיסו שלוש תוצאות.

## הגבלות

השתמשו ב-`def`, פרמטרים ובמושגי `scope` המפורשים בשאלה.

ללא מחלקות ומילונים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
11
17
22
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
def make_counter(start):
    current = start
    def add(amount):
        nonlocal current
        current += amount
        return current
    return add

first = make_counter(6)
second = make_counter(11)
print(first(5))
print(second(6))
print(first(11))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_39.md) | [כל תרגילי הנושא](README.md)

</div>
