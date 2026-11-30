<div dir="rtl">

# תרגיל 38: סגירה פנימית ו-nonlocal ב

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** אתגר

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `make_counter(start)` המגדירה משתנה מקומי `current` ומחזירה פעולה פנימית `add(amount)`.

- הפעולה הפנימית מעדכנת את `current` באמצעות `nonlocal` ומחזירה אותו.

- צרו שני מונים נפרדים שמתחילים ב-4,7.

- הוסיפו 3 לראשון, 4 לשני, ואז 7 לראשון; הדפיסו שלוש תוצאות.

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
7
11
14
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

first = make_counter(4)
second = make_counter(7)
print(first(3))
print(second(4))
print(first(7))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_37.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_39.md)

</div>
