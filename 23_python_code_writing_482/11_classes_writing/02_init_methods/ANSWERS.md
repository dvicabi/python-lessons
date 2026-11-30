# פתרונות לדוגמה | בנאים ומתודות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 11. בנאי ותצוגה א

**קוד הפתרון:**

```python
class Meter:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def report(self):
        return [self.name, self.value]

first = Meter("M1", 4)
second = Meter("M2", 9)
print(first.report())
print(second.report())
```

**דוגמה 1**

**פלט:**

```text
['M1', 4]
['M2', 9]
```

---

## 12. בנאי ותצוגה ב

**קוד הפתרון:**

```python
class Meter:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def report(self):
        return [self.name, self.value]

first = Meter("M1", 6)
second = Meter("M2", 12)
print(first.report())
print(second.report())
```

**דוגמה 1**

**פלט:**

```text
['M1', 6]
['M2', 12]
```

---

## 13. מכסה ושינוי מצב א

**קוד הפתרון:**

```python
class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def spend(self, qty):
        if qty > 0 and qty <= self.balance:
            self.balance -= qty
            return True
        return False

wallet = Wallet(9)
for qty in [3, 9, 6, 0]:
    print(wallet.spend(qty), wallet.balance)
```

**דוגמה 1**

**פלט:**

```text
True 6
False 6
True 0
False 0
```

---

## 14. מכסה ושינוי מצב ב

**קוד הפתרון:**

```python
class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def spend(self, qty):
        if qty > 0 and qty <= self.balance:
            self.balance -= qty
            return True
        return False

wallet = Wallet(12)
for qty in [5, 12, 7, 0]:
    print(wallet.spend(qty), wallet.balance)
```

**דוגמה 1**

**פלט:**

```text
True 7
False 7
True 0
False 0
```

---

## 15. מונה מוגבל א

**קוד הפתרון:**

```python
class Counter:
    def __init__(self, limit):
        self.limit = limit
        self.value = 0

    def add(self, amount):
        proposed = self.value + amount
        if proposed >= 0 and proposed <= self.limit:
            self.value = proposed
            return True
        return False

    def reset(self):
        self.value = 0

counter = Counter(9)
for amount in [4, 9, -3]:
    print(counter.add(amount), counter.value)
counter.reset()
print(counter.value)
```

**דוגמה 1**

**פלט:**

```text
True 4
False 4
True 1
0
```

---

## 16. מונה מוגבל ב

**קוד הפתרון:**

```python
class Counter:
    def __init__(self, limit):
        self.limit = limit
        self.value = 0

    def add(self, amount):
        proposed = self.value + amount
        if proposed >= 0 and proposed <= self.limit:
            self.value = proposed
            return True
        return False

    def reset(self):
        self.value = 0

counter = Counter(12)
for amount in [6, 12, -5]:
    print(counter.add(amount), counter.value)
counter.reset()
print(counter.value)
```

**דוגמה 1**

**פלט:**

```text
True 6
False 6
True 1
0
```

---

## 17. הרכבה בין אובייקטים א

**קוד הפתרון:**

```python
class Product:
    def __init__(self, price, stock):
        self.price = price
        self.stock = stock

    def take(self, qty):
        if qty > 0 and qty <= self.stock:
            self.stock -= qty
            return True
        return False

class Register:
    def __init__(self):
        self.revenue = 0

    def sell(self, product, qty):
        if product.take(qty):
            self.revenue += product.price * qty
            return True
        return False

product = Product(3, 9)
register = Register()
for qty in [4, 9, 5]:
    print(register.sell(product, qty), product.stock, register.revenue)
```

**דוגמה 1**

**פלט:**

```text
True 5 12
False 5 12
True 0 27
```

---

## 18. הרכבה בין אובייקטים ב

**קוד הפתרון:**

```python
class Product:
    def __init__(self, price, stock):
        self.price = price
        self.stock = stock

    def take(self, qty):
        if qty > 0 and qty <= self.stock:
            self.stock -= qty
            return True
        return False

class Register:
    def __init__(self):
        self.revenue = 0

    def sell(self, product, qty):
        if product.take(qty):
            self.revenue += product.price * qty
            return True
        return False

product = Product(5, 12)
register = Register()
for qty in [6, 12, 6]:
    print(register.sell(product, qty), product.stock, register.revenue)
```

**דוגמה 1**

**פלט:**

```text
True 6 30
False 6 30
True 0 60
```

---

## 19. ניהול אוסף אובייקטים א

**קוד הפתרון:**

```python
class Task:
    def __init__(self, code, minutes):
        self.code = code
        self.minutes = minutes

    def fits(self, free):
        return self.minutes <= free

class Planner:
    def __init__(self, free):
        self.free = free

    def choose(self, tasks):
        best = -1
        for i in range(len(tasks)):
            if tasks[i].fits(self.free):
                if best == -1 or tasks[i].minutes < tasks[best].minutes:
                    best = i
        if best == -1:
            return -1
        self.free -= tasks[best].minutes
        return tasks[best].code

tasks = [Task(11, 9), Task(12, 4), Task(13, 3)]
planner = Planner(9)
print(planner.choose(tasks), planner.free)
print(planner.choose(tasks), planner.free)
```

**דוגמה 1**

**פלט:**

```text
13 6
13 3
```

---

## 20. ניהול אוסף אובייקטים ב

**קוד הפתרון:**

```python
class Task:
    def __init__(self, code, minutes):
        self.code = code
        self.minutes = minutes

    def fits(self, free):
        return self.minutes <= free

class Planner:
    def __init__(self, free):
        self.free = free

    def choose(self, tasks):
        best = -1
        for i in range(len(tasks)):
            if tasks[i].fits(self.free):
                if best == -1 or tasks[i].minutes < tasks[best].minutes:
                    best = i
        if best == -1:
            return -1
        self.free -= tasks[best].minutes
        return tasks[best].code

tasks = [Task(11, 12), Task(12, 6), Task(13, 5)]
planner = Planner(12)
print(planner.choose(tasks), planner.free)
print(planner.choose(tasks), planner.free)
```

**דוגמה 1**

**פלט:**

```text
13 7
13 2
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
