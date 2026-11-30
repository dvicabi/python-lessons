<div dir="rtl">

# תרגיל 11: פעולת החלטה ג

**נושא:** פונקציות בסיסיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו פעולה `can_order(stock,qty)` שמחזירה `True` אם הכמות חיובית, אינה עולה על המלאי ואינה עולה על 9, אחרת `False`.

- קראו לה עבור מלאי 9 וכמויות 5,9,10,0 והדפיסו תוצאות.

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
True
True
False
False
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
def can_order(stock, qty):
    return qty > 0 and qty <= stock and qty <= 9

print(can_order(9, 5))
print(can_order(9, 9))
print(can_order(9, 10))
print(can_order(9, 0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_10.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_12.md)

</div>
