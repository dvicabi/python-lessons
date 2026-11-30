# פתרונות לדוגמה | מאפייני מחלקה ומתודות מיוחדות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 21. מאפיין מחלקה לספירת מופעים א

**קוד הפתרון:**

```python
class Ticket:
    total = 0

    def __init__(self, code):
        self.code = code
        Ticket.total += 1

first = Ticket(4)
second = Ticket(9)
print(Ticket.total, first.code, second.code)
third = Ticket(3)
print(Ticket.total, third.code)
```

**דוגמה 1**

**פלט:**

```text
2 4 9
3 3
```

---

## 22. מאפיין מחלקה לספירת מופעים ב

**קוד הפתרון:**

```python
class Ticket:
    total = 0

    def __init__(self, code):
        self.code = code
        Ticket.total += 1

first = Ticket(6)
second = Ticket(12)
print(Ticket.total, first.code, second.code)
third = Ticket(5)
print(Ticket.total, third.code)
```

**דוגמה 1**

**פלט:**

```text
2 6 12
3 5
```

---

## 23. classmethod להגדרת תעריף א

**קוד הפתרון:**

```python
class Service:
    rate = 3

    def __init__(self, units):
        self.units = units

    def cost(self):
        return self.units * self.rate

    @classmethod
    def set_rate(cls, new_rate):
        cls.rate = new_rate

first = Service(4)
second = Service(9)
print(first.cost(), second.cost())
Service.set_rate(5)
print(first.cost(), second.cost())
```

**דוגמה 1**

**פלט:**

```text
12 27
20 45
```

---

## 24. classmethod להגדרת תעריף ב

**קוד הפתרון:**

```python
class Service:
    rate = 5

    def __init__(self, units):
        self.units = units

    def cost(self):
        return self.units * self.rate

    @classmethod
    def set_rate(cls, new_rate):
        cls.rate = new_rate

first = Service(6)
second = Service(12)
print(first.cost(), second.cost())
Service.set_rate(7)
print(first.cost(), second.cost())
```

**דוגמה 1**

**פלט:**

```text
30 60
42 84
```

---

## 25. property לחישוב ערך נגזר א

**קוד הפתרון:**

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

rect = Rectangle(4, 9)
print(rect.area)
rect.width = 7
print(rect.area)
```

**דוגמה 1**

**פלט:**

```text
36
63
```

---

## 26. property לחישוב ערך נגזר ב

**קוד הפתרון:**

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

rect = Rectangle(6, 12)
print(rect.area)
rect.width = 11
print(rect.area)
```

**דוגמה 1**

**פלט:**

```text
72
132
```

---

## 27. מתודות __str__ ו-__len__ א

**קוד הפתרון:**

```python
class QueueBox:
    def __init__(self):
        self.items = []

    def add(self, value):
        self.items.append(value)

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return "Queue: " + str(len(self.items))

queue = QueueBox()
queue.add(4)
queue.add(9)
print(queue, len(queue))
queue.add(3)
print(queue, len(queue))
```

**דוגמה 1**

**פלט:**

```text
Queue: 2 2
Queue: 3 3
```

---

## 28. מתודות __str__ ו-__len__ ב

**קוד הפתרון:**

```python
class QueueBox:
    def __init__(self):
        self.items = []

    def add(self, value):
        self.items.append(value)

    def __len__(self):
        return len(self.items)

    def __str__(self):
        return "Queue: " + str(len(self.items))

queue = QueueBox()
queue.add(6)
queue.add(12)
print(queue, len(queue))
queue.add(5)
print(queue, len(queue))
```

**דוגמה 1**

**פלט:**

```text
Queue: 2 2
Queue: 3 3
```

---

## 29. מתודה מיוחדת להשוואה א

**קוד הפתרון:**

```python
class Score:
    def __init__(self, points):
        self.points = points

    def __lt__(self, other):
        return self.points < other.points

a = Score(4)
b = Score(9)
c = Score(4)
print(a < b, b < a, a < c)
c.points = 7
print(a < c)
```

**דוגמה 1**

**פלט:**

```text
True False False
True
```

---

## 30. מתודה מיוחדת להשוואה ב

**קוד הפתרון:**

```python
class Score:
    def __init__(self, points):
        self.points = points

    def __lt__(self, other):
        return self.points < other.points

a = Score(6)
b = Score(12)
c = Score(6)
print(a < b, b < a, a < c)
c.points = 11
print(a < c)
```

**דוגמה 1**

**פלט:**

```text
True False False
True
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
