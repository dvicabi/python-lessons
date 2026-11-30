<div dir="rtl">

# תרגיל 09: חיפוש אובייקט ושינוי מבוקר א

**נושא:** מחלקות ואובייקטים

**מקבץ:** אתגר

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה `Box`.

- צרו אובייקטים עם `code` ו-`free` לפי רשומות \[\[101, 4\], \[102, 9\], \[103, 3\]\].

- חפשו בלולאה את `code`=102.

- הפחיתו ממנו 3 מקומות רק אם מספיק מקום, והדפיסו `OK` או `NO` ולאחר מכן רשימת יתרות מכל האובייקטים בסדר המקורי.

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
OK
[4, 6, 3]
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
class Box:
    pass

boxes = []
for row in [[101, 4], [102, 9], [103, 3]]:
    box = Box()
    box.code = row[0]
    box.free = row[1]
    boxes.append(box)
status = "NO"
for box in boxes:
    if box.code == 102 and box.free >= 3:
        box.free -= 3
        status = "OK"
print(status)
remaining = []
for box in boxes:
    remaining.append(box.free)
print(remaining)
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[התרגיל הקודם](exercise_08.md) | [כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_10.md)

</div>
