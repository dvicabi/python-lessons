# פתרונות לדוגמה | מחלקות ואובייקטים

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. יצירת אובייקטים נפרדים א

**קוד הפתרון:**

```python
class Product:
    pass

a = Product()
b = Product()
a.name = "A"
a.stock = 4
b.name = "B"
b.stock = 9
print(a.name, a.stock, b.name, b.stock)
a.stock += 3
print(a.name, a.stock, b.name, b.stock)
```

**דוגמה 1**

**פלט:**

```text
A 4 B 9
A 7 B 9
```

---

## 02. יצירת אובייקטים נפרדים ב

**קוד הפתרון:**

```python
class Product:
    pass

a = Product()
b = Product()
a.name = "A"
a.stock = 6
b.name = "B"
b.stock = 12
print(a.name, a.stock, b.name, b.stock)
a.stock += 5
print(a.name, a.stock, b.name, b.stock)
```

**דוגמה 1**

**פלט:**

```text
A 6 B 12
A 11 B 12
```

---

## 03. שתי הפניות לאותו אובייקט א

**קוד הפתרון:**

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

**דוגמה 1**

**פלט:**

```text
6 6 4
True False
```

---

## 04. שתי הפניות לאותו אובייקט ב

**קוד הפתרון:**

```python
class Device:
    pass

first = Device()
first.energy = 12
alias = first
second = Device()
second.energy = 6
alias.energy -= 5
print(first.energy, alias.energy, second.energy)
print(first is alias, first is second)
```

**דוגמה 1**

**פלט:**

```text
7 7 6
True False
```

---

## 05. רשימה של אובייקטים א

**קוד הפתרון:**

```python
class Item:
    pass

items = []
for value in [4, 9, 3]:
    item = Item()
    item.amount = value
    items.append(item)
total = 0
for item in items:
    print(item.amount)
    total += item.amount
print("Total:", total)
```

**דוגמה 1**

**פלט:**

```text
4
9
3
Total: 16
```

---

## 06. רשימה של אובייקטים ב

**קוד הפתרון:**

```python
class Item:
    pass

items = []
for value in [6, 12, 5]:
    item = Item()
    item.amount = value
    items.append(item)
total = 0
for item in items:
    print(item.amount)
    total += item.amount
print("Total:", total)
```

**דוגמה 1**

**פלט:**

```text
6
12
5
Total: 23
```

---

## 07. מאפיין שאינו משותף א

**קוד הפתרון:**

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

**דוגמה 1**

**פלט:**

```text
[4, 9, 13] [3]
[4, 9, 13] [3, 4]
```

---

## 08. מאפיין שאינו משותף ב

**קוד הפתרון:**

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

**דוגמה 1**

**פלט:**

```text
[6, 12, 18] [5]
[6, 12, 18] [5, 6]
```

---

## 09. חיפוש אובייקט ושינוי מבוקר א

**קוד הפתרון:**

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

**דוגמה 1**

**פלט:**

```text
OK
[4, 6, 3]
```

---

## 10. חיפוש אובייקט ושינוי מבוקר ב

**קוד הפתרון:**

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

**דוגמה 1**

**פלט:**

```text
OK
[6, 7, 5]
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
