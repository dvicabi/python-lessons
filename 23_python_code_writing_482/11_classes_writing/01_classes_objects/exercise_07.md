<div dir="rtl">

# תרגיל 07: מאפיין שאינו משותף א

**נושא:** מחלקות ואובייקטים

**מקבץ:** מתקדם

[התרגיל הקודם](exercise_06.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_08.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה `Bag`.

- צרו שני תיקים.

- לכל תיק הגדירו רשימת `contents` עצמאית: \[4, 9\] ו-\[3\].

- הוסיפו 13 לתיק הראשון בלבד והדפיסו שתי רשימות.

- לאחר מכן הוסיפו 4 לתיק השני והדפיסו שוב.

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
[4, 9, 13] [3]
[4, 9, 13] [3, 4]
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
first.contents = [4, 9]
second.contents = [3]
first.contents.append(13)
print(first.contents, second.contents)
second.contents.append(4)
print(first.contents, second.contents)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_06.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_08.md)

</div>
