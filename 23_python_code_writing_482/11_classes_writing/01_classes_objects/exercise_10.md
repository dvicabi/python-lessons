<div dir="rtl">

# תרגיל 10: חיפוש אובייקט ושינוי מבוקר ב

**נושא:** מחלקות ואובייקטים

**מקבץ:** אתגר

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- הגדירו מחלקה ריקה `Box`.

- צרו אובייקטים עם `code` ו-`free` לפי רשומות \[\[101, 6\], \[102, 12\], \[103, 5\]\].

- חפשו בלולאה את `code`=102.

- הפחיתו ממנו 5 מקומות רק אם מספיק מקום, והדפיסו `OK` או `NO` ולאחר מכן רשימת יתרות מכל האובייקטים בסדר המקורי.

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
[6, 7, 5]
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
for row in [[101, 6], [102, 12], [103, 5]]:
    box = Box()
    box.code = row[0]
    box.free = row[1]
    boxes.append(box)
status = "NO"
for box in boxes:
    if box.code == 102 and box.free >= 5:
        box.free -= 5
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

[התרגיל הקודם](exercise_09.md) | [כל תרגילי הנושא](README.md)

</div>
