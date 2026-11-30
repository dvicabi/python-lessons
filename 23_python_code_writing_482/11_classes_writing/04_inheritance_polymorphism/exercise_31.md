<div dir="rtl">

# תרגיל 31: ירושה ודריסת מתודה א

**נושא:** ירושה ופולימורפיזם

**מקבץ:** בסיסי

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

---

## משימה

כתבו תוכנית חדשה לפי הדרישות הבאות:

- כתבו מחלקה `Device` עם `name` ומתודה `power` שמחזירה 4.

- כתבו מחלקה `AdvancedDevice` שיורשת ממנה ודורסת `power` כדי להחזיר 9.

- צרו מכשיר רגיל `A` ומתקדם `B`.

- הדפיסו `name` ו-`power` של כל אחד.

## הגבלות

ירושה, `super`, דריסת מתודות ופולימורפיזם.

ללא מילונים, סטים או טאפל.

---

## דוגמאות הרצה

אין להדפיס את כותרות הקלט והפלט.

### דוגמה 1

**קלט**

אין קלט.

**פלט נדרש**

<div dir="ltr">

```text
A 4
B 9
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
    def __init__(self, name):
        self.name = name

    def power(self):
        return 4

class AdvancedDevice(Device):
    def power(self):
        return 9

a = Device("A")
b = AdvancedDevice("B")
print(a.name, a.power())
print(b.name, b.power())
```

<!-- EXAMPLE SOLUTION END -->

</div>

</details>

---

[כל תרגילי הנושא](README.md) | [התרגיל הבא](exercise_32.md)

</div>
