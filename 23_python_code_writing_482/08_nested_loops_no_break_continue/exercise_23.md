<div dir="rtl">

# תרגיל 23: חלוקת עומסים ג

**נושא:** לולאות מקוננות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_22.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_24.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- קלטו `n` מספר משימות ותקציב כולל.

- לכל משימה קלטו מספר תתי-משימות ולאחריו את עלותן החיובית.

- חשבו עלות המשימה בלולאה פנימית.

- אשרו את כולה רק אם עלותה אינה עולה על התקציב שנותר וגם על 20.

- הדפיסו סטטוס ותקציב בכל משימה.

## הגבלות

שתי או שלוש לולאות מקוננות, תנאים ומונים; ללא רשימות או פונקציות שהגדרתם.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

<div dir="ltr">

```text
3
22
2
4
5
1
21
1
1
```

</div>

**פלט נדרש**

<div dir="ltr">

```text
OK 13
NO 13
OK 12
FINAL 12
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
n = int(input())
left = int(input())
for i in range(n):
    parts = int(input())
    cost = 0
    for j in range(parts):
        cost += int(input())
    if cost <= left and cost <= 20:
        left -= cost
        print("OK", left)
    else:
        print("NO", left)
print("FINAL", left)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_22.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_24.md)

</div>
