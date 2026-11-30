<div dir="rtl">

# תרגיל 10: פעולת החלטה ב

**נושא:** פונקציות בסיסיות

**מקבץ:** בינוני

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו פעולה `can_order(stock,qty)` שמחזירה `True` אם הכמות חיובית, אינה עולה על המלאי ואינה עולה על 7, אחרת `False`.

- קראו לה עבור מלאי 7 וכמויות 4,7,8,0 והדפיסו תוצאות.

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
    return qty > 0 and qty <= stock and qty <= 7

print(can_order(7, 4))
print(can_order(7, 7))
print(can_order(7, 8))
print(can_order(7, 0))
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_11.md)

</div>
