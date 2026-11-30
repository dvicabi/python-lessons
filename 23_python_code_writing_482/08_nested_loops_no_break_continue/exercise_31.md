<div dir="rtl">

# תרגיל 31: תכנון מארזים ג

**נושא:** לולאות מקוננות

**מקבץ:** אתגר

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו כמות יחידות רצויה (0–20).

- חפשו את כל השילובים של מספר מארזים בגודל 4 ובגודל 5, עד 10 מכל סוג, שמכסים בדיוק את הדרישה.

- בחרו את השילוב בעל מספר המארזים המינימלי, בשוויון הראשון בסריקה (מארזים מסוג ראשון בלולאה החיצונית).

- הדפיסו מספרים או `NONE`.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
20
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 4 4
```

</div>

### דוגמה 2

**קלט**

<div dir="ltr">

```text
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
NONE
```

</div>

### דוגמה 3

**קלט**

<div dir="ltr">

```text
0
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
0 0 0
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
target = int(input())
best_a = -1
best_b = -1
best_count = -1
for i in range(11):
    for j in range(11):
        if i * 4 + j * 5 == target:
            count = i + j
            if best_count == -1 or count < best_count:
                best_a = i
                best_b = j
                best_count = count
if best_count == -1:
    print("NONE")
else:
    print(best_a, best_b, best_count)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_30.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

</div>
