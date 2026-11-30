# פתרונות לדוגמה | ירושה ופולימורפיזם

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 31. ירושה ודריסת מתודה א

**קוד הפתרון:**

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

**דוגמה 1**

**פלט:**

```text
A 4
B 9
```

---

## 32. ירושה ודריסת מתודה ב

**קוד הפתרון:**

```python
class Device:
    def __init__(self, name):
        self.name = name

    def power(self):
        return 6

class AdvancedDevice(Device):
    def power(self):
        return 12

a = Device("A")
b = AdvancedDevice("B")
print(a.name, a.power())
print(b.name, b.power())
```

**דוגמה 1**

**פלט:**

```text
A 6
B 12
```

---

## 33. בנאי של מחלקת בסיס באמצעות super א

**קוד הפתרון:**

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self, qty):
        return self.price * qty

class DiscountProduct(Product):
    def __init__(self, name, price, discount):
        super().__init__(name, price)
        self.discount = discount

    def total(self, qty):
        return (self.price - self.discount) * qty

a = Product("A", 9)
b = DiscountProduct("B", 9, 3)
print(a.total(4), b.total(4))
```

**דוגמה 1**

**פלט:**

```text
36 24
```

---

## 34. בנאי של מחלקת בסיס באמצעות super ב

**קוד הפתרון:**

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def total(self, qty):
        return self.price * qty

class DiscountProduct(Product):
    def __init__(self, name, price, discount):
        super().__init__(name, price)
        self.discount = discount

    def total(self, qty):
        return (self.price - self.discount) * qty

a = Product("A", 12)
b = DiscountProduct("B", 12, 5)
print(a.total(6), b.total(6))
```

**דוגמה 1**

**פלט:**

```text
72 42
```

---

## 35. פולימורפיזם ברשימת אובייקטים א

**קוד הפתרון:**

```python
class Task:
    def __init__(self, units):
        self.units = units

    def cost(self):
        return self.units

class HeavyTask(Task):
    def cost(self):
        return self.units * 3

tasks = [Task(4), HeavyTask(9), Task(3)]
total = 0
for task in tasks:
    value = task.cost()
    total += value
    print(value)
print("Total:", total)
```

**דוגמה 1**

**פלט:**

```text
4
27
3
Total: 34
```

---

## 36. פולימורפיזם ברשימת אובייקטים ב

**קוד הפתרון:**

```python
class Task:
    def __init__(self, units):
        self.units = units

    def cost(self):
        return self.units

class HeavyTask(Task):
    def cost(self):
        return self.units * 5

tasks = [Task(6), HeavyTask(12), Task(5)]
total = 0
for task in tasks:
    value = task.cost()
    total += value
    print(value)
print("Total:", total)
```

**דוגמה 1**

**פלט:**

```text
6
60
5
Total: 71
```

---

## 37. הרחבת מתודה עם super א

**קוד הפתרון:**

```python
class Report:
    def __init__(self, points):
        self.points = points

    def score(self):
        return self.points * 2

class BonusReport(Report):
    def __init__(self, points, bonus):
        super().__init__(points)
        self.bonus = bonus

    def score(self):
        return super().score() + self.bonus

first = Report(4)
second = BonusReport(9, 3)
print(first.score(), second.score())
second.points = 4
print(first.score(), second.score())
```

**דוגמה 1**

**פלט:**

```text
8 21
8 11
```

---

## 38. הרחבת מתודה עם super ב

**קוד הפתרון:**

```python
class Report:
    def __init__(self, points):
        self.points = points

    def score(self):
        return self.points * 2

class BonusReport(Report):
    def __init__(self, points, bonus):
        super().__init__(points)
        self.bonus = bonus

    def score(self):
        return super().score() + self.bonus

first = Report(6)
second = BonusReport(12, 5)
print(first.score(), second.score())
second.points = 6
print(first.score(), second.score())
```

**דוגמה 1**

**פלט:**

```text
12 29
12 17
```

---

## 39. מערכת רכיבים עם ירושה א

**קוד הפתרון:**

```python
class Account:
    def __init__(self, balance):
        self.balance = balance

    def charge(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return True
        return False

class FeeAccount(Account):
    def charge(self, amount):
        if amount <= 0:
            return False
        return super().charge(amount + 3)

class Manager:
    def __init__(self, accounts):
        self.accounts = accounts

    def process(self, index, amount):
        if index < 0 or index >= len(self.accounts):
            return False
        return self.accounts[index].charge(amount)

a = Account(9)
b = FeeAccount(9)
manager = Manager([a, b])
for row in [[0, 4], [1, 4], [1, 9], [2, 1], [1, 0]]:
    print(manager.process(row[0], row[1]), a.balance, b.balance)
```

**דוגמה 1**

**פלט:**

```text
True 5 9
True 5 2
False 5 2
False 5 2
False 5 2
```

---

## 40. מערכת רכיבים עם ירושה ב

**קוד הפתרון:**

```python
class Account:
    def __init__(self, balance):
        self.balance = balance

    def charge(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            return True
        return False

class FeeAccount(Account):
    def charge(self, amount):
        if amount <= 0:
            return False
        return super().charge(amount + 5)

class Manager:
    def __init__(self, accounts):
        self.accounts = accounts

    def process(self, index, amount):
        if index < 0 or index >= len(self.accounts):
            return False
        return self.accounts[index].charge(amount)

a = Account(12)
b = FeeAccount(12)
manager = Manager([a, b])
for row in [[0, 6], [1, 6], [1, 12], [2, 1], [1, 0]]:
    print(manager.process(row[0], row[1]), a.balance, b.balance)
```

**דוגמה 1**

**פלט:**

```text
True 6 12
True 6 1
False 6 1
False 6 1
False 6 1
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
