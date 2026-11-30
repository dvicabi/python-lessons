# פתרונות לדוגמה | פרמטרים, ברירות מחדל ותחום משתנים

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 21. פרמטר ברירת מחדל א

**קוד הפתרון:**

```python
def scale(value, factor=2):
    return value * factor

print(scale(3))
print(scale(3, 5))
print(scale(0))
```

**דוגמה 1**

**פלט:**

```text
6
15
0
```

---

## 22. פרמטר ברירת מחדל ב

**קוד הפתרון:**

```python
def scale(value, factor=3):
    return value * factor

print(scale(4))
print(scale(4, 7))
print(scale(0))
```

**דוגמה 1**

**פלט:**

```text
12
28
0
```

---

## 23. פרמטר ברירת מחדל ג

**קוד הפתרון:**

```python
def scale(value, factor=4):
    return value * factor

print(scale(5))
print(scale(5, 9))
print(scale(0))
```

**דוגמה 1**

**פלט:**

```text
20
45
0
```

---

## 24. פרמטר ברירת מחדל ד

**קוד הפתרון:**

```python
def scale(value, factor=5):
    return value * factor

print(scale(6))
print(scale(6, 11))
print(scale(0))
```

**דוגמה 1**

**פלט:**

```text
30
66
0
```

---

## 25. משתנה מקומי א

**קוד הפתרון:**

```python
score = 5
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 2))
print(score)
print(adjust(score, 3))
```

**דוגמה 1**

**פלט:**

```text
7
5
8
```

---

## 26. משתנה מקומי ב

**קוד הפתרון:**

```python
score = 7
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 3))
print(score)
print(adjust(score, 4))
```

**דוגמה 1**

**פלט:**

```text
10
7
11
```

---

## 27. משתנה מקומי ג

**קוד הפתרון:**

```python
score = 9
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 4))
print(score)
print(adjust(score, 5))
```

**דוגמה 1**

**פלט:**

```text
13
9
14
```

---

## 28. משתנה מקומי ד

**קוד הפתרון:**

```python
score = 11
def adjust(score, bonus):
    score += bonus
    return score

print(adjust(score, 5))
print(score)
print(adjust(score, 6))
```

**דוגמה 1**

**פלט:**

```text
16
11
17
```

---

## 29. מנגנון צבירה גלובלי א

**קוד הפתרון:**

```python
counter = 3
def record(amount):
    global counter
    counter += amount
    return counter

print(record(5))
print(record(2))
print(counter)
```

**דוגמה 1**

**פלט:**

```text
8
10
10
```

---

## 30. מנגנון צבירה גלובלי ב

**קוד הפתרון:**

```python
counter = 4
def record(amount):
    global counter
    counter += amount
    return counter

print(record(7))
print(record(3))
print(counter)
```

**דוגמה 1**

**פלט:**

```text
11
14
14
```

---

## 31. מנגנון צבירה גלובלי ג

**קוד הפתרון:**

```python
counter = 5
def record(amount):
    global counter
    counter += amount
    return counter

print(record(9))
print(record(4))
print(counter)
```

**דוגמה 1**

**פלט:**

```text
14
18
18
```

---

## 32. מנגנון צבירה גלובלי ד

**קוד הפתרון:**

```python
counter = 6
def record(amount):
    global counter
    counter += amount
    return counter

print(record(11))
print(record(5))
print(counter)
```

**דוגמה 1**

**פלט:**

```text
17
22
22
```

---

## 33. פעולה אנונימית קצרה א

**קוד הפתרון:**

```python
score_calc = lambda x: x * 2 + 3
print(score_calc(0))
print(score_calc(3))
print(score_calc(5))
```

**דוגמה 1**

**פלט:**

```text
3
9
13
```

---

## 34. פעולה אנונימית קצרה ב

**קוד הפתרון:**

```python
score_calc = lambda x: x * 3 + 4
print(score_calc(0))
print(score_calc(4))
print(score_calc(7))
```

**דוגמה 1**

**פלט:**

```text
4
16
25
```

---

## 35. פעולה אנונימית קצרה ג

**קוד הפתרון:**

```python
score_calc = lambda x: x * 4 + 5
print(score_calc(0))
print(score_calc(5))
print(score_calc(9))
```

**דוגמה 1**

**פלט:**

```text
5
25
41
```

---

## 36. פעולה אנונימית קצרה ד

**קוד הפתרון:**

```python
score_calc = lambda x: x * 5 + 6
print(score_calc(0))
print(score_calc(6))
print(score_calc(11))
```

**דוגמה 1**

**פלט:**

```text
6
36
61
```

---

## 37. סגירה פנימית ו-nonlocal א

**קוד הפתרון:**

```python
def make_counter(start):
    current = start
    def add(amount):
        nonlocal current
        current += amount
        return current
    return add

first = make_counter(3)
second = make_counter(5)
print(first(2))
print(second(3))
print(first(5))
```

**דוגמה 1**

**פלט:**

```text
5
8
10
```

---

## 38. סגירה פנימית ו-nonlocal ב

**קוד הפתרון:**

```python
def make_counter(start):
    current = start
    def add(amount):
        nonlocal current
        current += amount
        return current
    return add

first = make_counter(4)
second = make_counter(7)
print(first(3))
print(second(4))
print(first(7))
```

**דוגמה 1**

**פלט:**

```text
7
11
14
```

---

## 39. סגירה פנימית ו-nonlocal ג

**קוד הפתרון:**

```python
def make_counter(start):
    current = start
    def add(amount):
        nonlocal current
        current += amount
        return current
    return add

first = make_counter(5)
second = make_counter(9)
print(first(4))
print(second(5))
print(first(9))
```

**דוגמה 1**

**פלט:**

```text
9
14
18
```

---

## 40. סגירה פנימית ו-nonlocal ד

**קוד הפתרון:**

```python
def make_counter(start):
    current = start
    def add(amount):
        nonlocal current
        current += amount
        return current
    return add

first = make_counter(6)
second = make_counter(11)
print(first(5))
print(second(6))
print(first(11))
```

**דוגמה 1**

**פלט:**

```text
11
17
22
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
