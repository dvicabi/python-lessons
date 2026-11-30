<div dir="rtl">

# תרגיל 37: סגירה פנימית ו-nonlocal א

**נושא:** פרמטרים, ברירות מחדל ותחום משתנים

**מקבץ:** אתגר

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `make_counter(start)` המגדירה משתנה מקומי `current` ומחזירה פעולה פנימית `add(amount)`.

- הפעולה הפנימית מעדכנת את `current` באמצעות `nonlocal` ומחזירה אותו.

- צרו שני מונים נפרדים שמתחילים ב-3,5.

- הוסיפו 2 לראשון, 3 לשני, ואז 5 לראשון; הדפיסו שלוש תוצאות.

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
5
8
10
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

first = make_counter(3)
second = make_counter(5)
print(first(2))
print(second(3))
print(first(5))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_36.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_38.md)

</div>
