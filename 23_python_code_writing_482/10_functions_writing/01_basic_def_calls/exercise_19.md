<div dir="rtl">

# תרגיל 19: פעולה לעיבוד רצף ג

**נושא:** פונקציות בסיסיות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `update(score,value)` שמחזירה `score`+`value` אם `value` לפחות 5, אחרת `score`-4.

- קלטו `n` ומצב התחלתי, ולאחריהם `n` ערכים.

- בכל סבב השתמשו בערך שמוחזר מהפעולה כמצב החדש והדפיסו אותו.

- בסוף הדפיסו `FINAL`.

## הגבלות

הגדרה, פרמטרים, `print` ו-`return`; ללא מחלקות או מבני נתונים.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
4
9
5
4
9
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
14
10
19
15
FINAL 15
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
0
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
FINAL 0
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
def update(score, value):
    if value >= 5:
        return score + value
    return score - 4

n = int(input())
score = int(input())
for i in range(n):
    value = int(input())
    score = update(score, value)
    print(score)
print("FINAL", score)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_18.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_20.md)

</div>
