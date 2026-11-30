<div dir="rtl">

# תרגיל 08: מאפיין שאינו משותף ב

**נושא:** מחלקות ואובייקטים

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_07.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_09.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה `Bag`.

- צרו שני תיקים.

- לכל תיק הגדירו רשימת `contents` עצמאית: \[6, 12\] ו-\[5\].

- הוסיפו 18 לתיק הראשון בלבד והדפיסו שתי רשימות.

- לאחר מכן הוסיפו 6 לתיק השני והדפיסו שוב.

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
[6, 12, 18] [5]
[6, 12, 18] [5, 6]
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
class Bag:
    pass

first = Bag()
second = Bag()
first.contents = [6, 12]
second.contents = [5]
first.contents.append(18)
print(first.contents, second.contents)
second.contents.append(6)
print(first.contents, second.contents)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_07.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_09.md)

</div>
