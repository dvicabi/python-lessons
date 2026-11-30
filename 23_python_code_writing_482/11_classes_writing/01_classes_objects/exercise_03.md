<div dir="rtl">

# תרגיל 03: שתי הפניות לאותו אובייקט א

**נושא:** מחלקות ואובייקטים

**מקבץ:** בסיסי

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה `Device`.

- צרו מכשיר ראשון עם `energy`=9 ושמרו אליו הפניה נוספת בשם `alias`.

- צרו מכשיר נפרד עם `energy`=4.

- הפחיתו 3 דרך `alias`, והדפיסו את האנרגיה של שלוש ההפניות ואת בדיקת הזהות של שתי ההפניות הראשונות ושל המכשיר הנפרד.

- השתמשו ב-`is`.

## הגבלות

מחלקות, מופעים, מאפיינים ורשימות.

ללא מתודות מיוחדות בשלב זה.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
6 6 4
True False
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
class Device:
    pass

first = Device()
first.energy = 9
alias = first
second = Device()
second.energy = 4
alias.energy -= 3
print(first.energy, alias.energy, second.energy)
print(first is alias, first is second)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_02.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_04.md)

</div>
