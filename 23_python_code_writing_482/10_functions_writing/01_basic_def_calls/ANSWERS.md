# פתרונות לדוגמה | פונקציות בסיסיות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. פעולה שמדפיסה הודעה א

**קוד הפתרון:**

```python
def show_status(name, units):
    print(name, "UNITS:", units)

show_status("A", 3)
show_status("B", 5)
```

**דוגמה 1**

**פלט:**

```text
A UNITS: 3
B UNITS: 5
```

---

## 02. פעולה שמדפיסה הודעה ב

**קוד הפתרון:**

```python
def show_status(name, units):
    print(name, "UNITS:", units)

show_status("A", 4)
show_status("B", 7)
```

**דוגמה 1**

**פלט:**

```text
A UNITS: 4
B UNITS: 7
```

---

## 03. פעולה שמדפיסה הודעה ג

**קוד הפתרון:**

```python
def show_status(name, units):
    print(name, "UNITS:", units)

show_status("A", 5)
show_status("B", 9)
```

**דוגמה 1**

**פלט:**

```text
A UNITS: 5
B UNITS: 9
```

---

## 04. פעולה שמדפיסה הודעה ד

**קוד הפתרון:**

```python
def show_status(name, units):
    print(name, "UNITS:", units)

show_status("A", 6)
show_status("B", 11)
```

**דוגמה 1**

**פלט:**

```text
A UNITS: 6
B UNITS: 11
```

---

## 05. פעולה מחזירה תוצאה א

**קוד הפתרון:**

```python
def cost(price, qty):
    return price * qty + 2

print(cost(3, 5))
print(cost(0, 0))
```

**דוגמה 1**

**פלט:**

```text
17
2
```

---

## 06. פעולה מחזירה תוצאה ב

**קוד הפתרון:**

```python
def cost(price, qty):
    return price * qty + 3

print(cost(4, 7))
print(cost(0, 0))
```

**דוגמה 1**

**פלט:**

```text
31
3
```

---

## 07. פעולה מחזירה תוצאה ג

**קוד הפתרון:**

```python
def cost(price, qty):
    return price * qty + 4

print(cost(5, 9))
print(cost(0, 0))
```

**דוגמה 1**

**פלט:**

```text
49
4
```

---

## 08. פעולה מחזירה תוצאה ד

**קוד הפתרון:**

```python
def cost(price, qty):
    return price * qty + 5

print(cost(6, 11))
print(cost(0, 0))
```

**דוגמה 1**

**פלט:**

```text
71
5
```

---

## 09. פעולת החלטה א

**קוד הפתרון:**

```python
def can_order(stock, qty):
    return qty > 0 and qty <= stock and qty <= 5

print(can_order(5, 3))
print(can_order(5, 5))
print(can_order(5, 6))
print(can_order(5, 0))
```

**דוגמה 1**

**פלט:**

```text
True
True
False
False
```

---

## 10. פעולת החלטה ב

**קוד הפתרון:**

```python
def can_order(stock, qty):
    return qty > 0 and qty <= stock and qty <= 7

print(can_order(7, 4))
print(can_order(7, 7))
print(can_order(7, 8))
print(can_order(7, 0))
```

**דוגמה 1**

**פלט:**

```text
True
True
False
False
```

---

## 11. פעולת החלטה ג

**קוד הפתרון:**

```python
def can_order(stock, qty):
    return qty > 0 and qty <= stock and qty <= 9

print(can_order(9, 5))
print(can_order(9, 9))
print(can_order(9, 10))
print(can_order(9, 0))
```

**דוגמה 1**

**פלט:**

```text
True
True
False
False
```

---

## 12. פעולת החלטה ד

**קוד הפתרון:**

```python
def can_order(stock, qty):
    return qty > 0 and qty <= stock and qty <= 11

print(can_order(11, 6))
print(can_order(11, 11))
print(can_order(11, 12))
print(can_order(11, 0))
```

**דוגמה 1**

**פלט:**

```text
True
True
False
False
```

---

## 13. שימוש חוזר בשתי פעולות א

**קוד הפתרון:**

```python
def unit_cost(qty):
    return qty * 2

def order_total(qty, fee):
    return unit_cost(qty) + fee

qty = int(input())
fee = int(input())
print(unit_cost(qty))
print(order_total(qty, fee))
```

**דוגמה 1: קלט**

```text
3
5
```

**פלט:**

```text
6
11
```

**דוגמה 2: קלט**

```text
0
2
```

**פלט:**

```text
0
2
```

---

## 14. שימוש חוזר בשתי פעולות ב

**קוד הפתרון:**

```python
def unit_cost(qty):
    return qty * 3

def order_total(qty, fee):
    return unit_cost(qty) + fee

qty = int(input())
fee = int(input())
print(unit_cost(qty))
print(order_total(qty, fee))
```

**דוגמה 1: קלט**

```text
4
7
```

**פלט:**

```text
12
19
```

**דוגמה 2: קלט**

```text
0
2
```

**פלט:**

```text
0
2
```

---

## 15. שימוש חוזר בשתי פעולות ג

**קוד הפתרון:**

```python
def unit_cost(qty):
    return qty * 4

def order_total(qty, fee):
    return unit_cost(qty) + fee

qty = int(input())
fee = int(input())
print(unit_cost(qty))
print(order_total(qty, fee))
```

**דוגמה 1: קלט**

```text
5
9
```

**פלט:**

```text
20
29
```

**דוגמה 2: קלט**

```text
0
2
```

**פלט:**

```text
0
2
```

---

## 16. שימוש חוזר בשתי פעולות ד

**קוד הפתרון:**

```python
def unit_cost(qty):
    return qty * 5

def order_total(qty, fee):
    return unit_cost(qty) + fee

qty = int(input())
fee = int(input())
print(unit_cost(qty))
print(order_total(qty, fee))
```

**דוגמה 1: קלט**

```text
6
11
```

**פלט:**

```text
30
41
```

**דוגמה 2: קלט**

```text
0
2
```

**פלט:**

```text
0
2
```

---

## 17. פעולה לעיבוד רצף א

**קוד הפתרון:**

```python
def update(score, value):
    if value >= 3:
        return score + value
    return score - 2

n = int(input())
score = int(input())
for i in range(n):
    value = int(input())
    score = update(score, value)
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
5
3
2
5
0
```

**פלט:**

```text
8
6
11
9
FINAL 9
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
FINAL 0
```

---

## 18. פעולה לעיבוד רצף ב

**קוד הפתרון:**

```python
def update(score, value):
    if value >= 4:
        return score + value
    return score - 3

n = int(input())
score = int(input())
for i in range(n):
    value = int(input())
    score = update(score, value)
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
7
4
3
7
0
```

**פלט:**

```text
11
8
15
12
FINAL 12
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
FINAL 0
```

---

## 19. פעולה לעיבוד רצף ג

**קוד הפתרון:**

```python
def update(score, value):
    if value >= 5:
        return score + value
    return score - 4

n = int(input())
score = int(input())
for i in range(n):
    value = int(input())
    score = update(score, value)
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
9
5
4
9
0
```

**פלט:**

```text
14
10
19
15
FINAL 15
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
FINAL 0
```

---

## 20. פעולה לעיבוד רצף ד

**קוד הפתרון:**

```python
def update(score, value):
    if value >= 6:
        return score + value
    return score - 5

n = int(input())
score = int(input())
for i in range(n):
    value = int(input())
    score = update(score, value)
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
11
6
5
11
0
```

**פלט:**

```text
17
12
23
18
FINAL 18
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
FINAL 0
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
