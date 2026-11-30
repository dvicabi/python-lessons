<div dir="rtl">

# תרגיל 39: סגירה פנימית ו-nonlocal ג

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** אתגר

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `make_counter(start)` המגדירה משתנה מקומי `current` ומחזירה פעולה פנימית `add(amount)`.

- הפעולה הפנימית מעדכנת את `current` באמצעות `nonlocal` ומחזירה אותו.

- צרו שני מונים נפרדים שמתחילים ב-5,9.

- הוסיפו 4 לראשון, 5 לשני, ואז 9 לראשון; הדפיסו שלוש תוצאות.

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
9
14
18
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

first = make_counter(5)
second = make_counter(9)
print(first(4))
print(second(5))
print(first(9))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_38.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_40.md)

</div>
