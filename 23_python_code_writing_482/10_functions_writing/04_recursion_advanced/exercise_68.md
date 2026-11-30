<div dir="rtl">

# תרגיל 68: רקורסיה: ירידה ועלייה ד

**נושא:** רקורסיה

**מקבץ:** בינוני

[התרגיל הקודם](exercise_67.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_69.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `walk(n)` שמדפיסה `DOWN` ואת `n` לפני קריאה עצמית עם `n`-1, ו-`UP` ואת `n` אחרי הקריאה.

- כאשר `n`=0, הדפיסו `BASE` בלבד וחזרו.

- קראו עם 6.

## הגבלות

רקורסיה עם תנאי עצירה; ללא לולאות בפתרון הפעולה.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
DOWN 6
DOWN 5
DOWN 4
DOWN 3
DOWN 2
DOWN 1
BASE
UP 1
UP 2
UP 3
UP 4
UP 5
UP 6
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
def walk(n):
    if n == 0:
        print("BASE")
        return
    print("DOWN", n)
    walk(n - 1)
    print("UP", n)

walk(6)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_67.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_69.md)

</div>
