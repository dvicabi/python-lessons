<div dir="rtl">

# תרגיל 12: פעולת החלטה ד

**נושא:** פונקציות בסיסיות

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו פעולה `can_order(stock,qty)` שמחזירה `True` אם הכמות חיובית, אינה עולה על המלאי ואינה עולה על 11, אחרת `False`.

- קראו לה עבור מלאי 11 וכמויות 6,11,12,0 והדפיסו תוצאות.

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
    return qty > 0 and qty <= stock and qty <= 11

print(can_order(11, 6))
print(can_order(11, 11))
print(can_order(11, 12))
print(can_order(11, 0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_11.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_13.md)

</div>
