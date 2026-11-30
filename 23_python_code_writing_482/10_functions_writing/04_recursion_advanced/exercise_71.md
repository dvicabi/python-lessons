<div dir="rtl">

# תרגיל 71: רקורסיה: ספירת ספרות ג

**נושא:** רקורסיה

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_70.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_72.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו `digit_hits(n,threshold)` שמחזירה מספר ספרות לפחות `threshold` במספר חיובי, באמצעות שארית וחלוקה שלמה ורקורסיה בלבד.

- כאשר `n`=0, החזירו 0 (סוף סריקה).

- בדקו עם 58306 וסף 4, עם 5 וסף 5, ועם 0.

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
3
1
0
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
def digit_hits(n, threshold):
    if n == 0:
        return 0
    digit = n % 10
    rest = n // 10
    count = 0
    if digit >= threshold:
        count = 1
    return count + digit_hits(rest, threshold)

print(digit_hits(58306, 4))
print(digit_hits(5, 5))
print(digit_hits(0, 4))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_70.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_72.md)

</div>
