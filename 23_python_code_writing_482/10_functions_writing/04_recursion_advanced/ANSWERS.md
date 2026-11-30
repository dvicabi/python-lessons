# פתרונות לדוגמה | רקורסיה

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 61. רקורסיה: סכום סדרה א

**קוד הפתרון:**

```python
def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)

print(recursive_sum(3))
print(recursive_sum(5))
print(recursive_sum(0))
```

**דוגמה 1**

**פלט:**

```text
6
15
0
```

---

## 62. רקורסיה: סכום סדרה ב

**קוד הפתרון:**

```python
def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)

print(recursive_sum(4))
print(recursive_sum(7))
print(recursive_sum(0))
```

**דוגמה 1**

**פלט:**

```text
10
28
0
```

---

## 63. רקורסיה: סכום סדרה ג

**קוד הפתרון:**

```python
def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)

print(recursive_sum(5))
print(recursive_sum(9))
print(recursive_sum(0))
```

**דוגמה 1**

**פלט:**

```text
15
45
0
```

---

## 64. רקורסיה: סכום סדרה ד

**קוד הפתרון:**

```python
def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)

print(recursive_sum(6))
print(recursive_sum(11))
print(recursive_sum(0))
```

**דוגמה 1**

**פלט:**

```text
21
66
0
```

---

## 65. רקורסיה: ירידה ועלייה א

**קוד הפתרון:**

```python
def walk(n):
    if n == 0:
        print("BASE")
        return
    print("DOWN", n)
    walk(n - 1)
    print("UP", n)

walk(3)
```

**דוגמה 1**

**פלט:**

```text
DOWN 3
DOWN 2
DOWN 1
BASE
UP 1
UP 2
UP 3
```

---

## 66. רקורסיה: ירידה ועלייה ב

**קוד הפתרון:**

```python
def walk(n):
    if n == 0:
        print("BASE")
        return
    print("DOWN", n)
    walk(n - 1)
    print("UP", n)

walk(4)
```

**דוגמה 1**

**פלט:**

```text
DOWN 4
DOWN 3
DOWN 2
DOWN 1
BASE
UP 1
UP 2
UP 3
UP 4
```

---

## 67. רקורסיה: ירידה ועלייה ג

**קוד הפתרון:**

```python
def walk(n):
    if n == 0:
        print("BASE")
        return
    print("DOWN", n)
    walk(n - 1)
    print("UP", n)

walk(5)
```

**דוגמה 1**

**פלט:**

```text
DOWN 5
DOWN 4
DOWN 3
DOWN 2
DOWN 1
BASE
UP 1
UP 2
UP 3
UP 4
UP 5
```

---

## 68. רקורסיה: ירידה ועלייה ד

**קוד הפתרון:**

```python
def walk(n):
    if n == 0:
        print("BASE")
        return
    print("DOWN", n)
    walk(n - 1)
    print("UP", n)

walk(6)
```

**דוגמה 1**

**פלט:**

```text
DOWN 6
DOWN 5
DOWN 4
DOWN 3
DOWN 2
DOWN 1
BASE
UP 1
UP 2
UP 3
UP 4
UP 5
UP 6
```

---

## 69. רקורסיה: ספירת ספרות א

**קוד הפתרון:**

```python
def digit_hits(n, threshold):
    if n == 0:
        return 0
    digit = n % 10
    rest = n // 10
    count = 0
    if digit >= threshold:
        count = 1
    return count + digit_hits(rest, threshold)

print(digit_hits(58306, 2))
print(digit_hits(3, 3))
print(digit_hits(0, 2))
```

**דוגמה 1**

**פלט:**

```text
4
1
0
```

---

## 70. רקורסיה: ספירת ספרות ב

**קוד הפתרון:**

```python
def digit_hits(n, threshold):
    if n == 0:
        return 0
    digit = n % 10
    rest = n // 10
    count = 0
    if digit >= threshold:
        count = 1
    return count + digit_hits(rest, threshold)

print(digit_hits(58306, 3))
print(digit_hits(4, 4))
print(digit_hits(0, 3))
```

**דוגמה 1**

**פלט:**

```text
4
1
0
```

---

## 71. רקורסיה: ספירת ספרות ג

**קוד הפתרון:**

```python
def digit_hits(n, threshold):
    if n == 0:
        return 0
    digit = n % 10
    rest = n // 10
    count = 0
    if digit >= threshold:
        count = 1
    return count + digit_hits(rest, threshold)

print(digit_hits(58306, 4))
print(digit_hits(5, 5))
print(digit_hits(0, 4))
```

**דוגמה 1**

**פלט:**

```text
3
1
0
```

---

## 72. רקורסיה: ספירת ספרות ד

**קוד הפתרון:**

```python
def digit_hits(n, threshold):
    if n == 0:
        return 0
    digit = n % 10
    rest = n // 10
    count = 0
    if digit >= threshold:
        count = 1
    return count + digit_hits(rest, threshold)

print(digit_hits(58306, 5))
print(digit_hits(6, 6))
print(digit_hits(0, 5))
```

**דוגמה 1**

**פלט:**

```text
3
1
0
```

---

## 73. רקורסיה: סכום מותנה ברשימה א

**קוד הפתרון:**

```python
def sum_from(numbers, index, limit):
    if index == len(numbers):
        return 0
    total = 0
    if numbers[index] >= limit:
        total = numbers[index]
    return total + sum_from(numbers, index + 1, limit)

numbers = [3, 5, 2, 4, 5]
print(sum_from(numbers, 0, 3))
print(sum_from(numbers, 2, 3))
print(sum_from([], 0, 3))
```

**דוגמה 1**

**פלט:**

```text
17
9
0
```

---

## 74. רקורסיה: סכום מותנה ברשימה ב

**קוד הפתרון:**

```python
def sum_from(numbers, index, limit):
    if index == len(numbers):
        return 0
    total = 0
    if numbers[index] >= limit:
        total = numbers[index]
    return total + sum_from(numbers, index + 1, limit)

numbers = [4, 7, 3, 6, 6]
print(sum_from(numbers, 0, 4))
print(sum_from(numbers, 2, 4))
print(sum_from([], 0, 4))
```

**דוגמה 1**

**פלט:**

```text
23
12
0
```

---

## 75. רקורסיה: סכום מותנה ברשימה ג

**קוד הפתרון:**

```python
def sum_from(numbers, index, limit):
    if index == len(numbers):
        return 0
    total = 0
    if numbers[index] >= limit:
        total = numbers[index]
    return total + sum_from(numbers, index + 1, limit)

numbers = [5, 9, 4, 8, 7]
print(sum_from(numbers, 0, 5))
print(sum_from(numbers, 2, 5))
print(sum_from([], 0, 5))
```

**דוגמה 1**

**פלט:**

```text
29
15
0
```

---

## 76. רקורסיה: סכום מותנה ברשימה ד

**קוד הפתרון:**

```python
def sum_from(numbers, index, limit):
    if index == len(numbers):
        return 0
    total = 0
    if numbers[index] >= limit:
        total = numbers[index]
    return total + sum_from(numbers, index + 1, limit)

numbers = [6, 11, 5, 10, 8]
print(sum_from(numbers, 0, 6))
print(sum_from(numbers, 2, 6))
print(sum_from([], 0, 6))
```

**דוגמה 1**

**פלט:**

```text
35
18
0
```

---

## 77. רקורסיה: מסלולים ברשת קטנה א

**קוד הפתרון:**

```python
def paths(r, c):
    if r == 0 or c == 0:
        return 1
    return paths(r - 1, c) + paths(r, c - 1)

print(paths(2, 2))
print(paths(0, 3))
print(paths(2, 2))
```

**דוגמה 1**

**פלט:**

```text
6
1
6
```

---

## 78. רקורסיה: מסלולים ברשת קטנה ב

**קוד הפתרון:**

```python
def paths(r, c):
    if r == 0 or c == 0:
        return 1
    return paths(r - 1, c) + paths(r, c - 1)

print(paths(3, 2))
print(paths(0, 4))
print(paths(2, 3))
```

**דוגמה 1**

**פלט:**

```text
10
1
10
```

---

## 79. רקורסיה: מסלולים ברשת קטנה ג

**קוד הפתרון:**

```python
def paths(r, c):
    if r == 0 or c == 0:
        return 1
    return paths(r - 1, c) + paths(r, c - 1)

print(paths(4, 2))
print(paths(0, 5))
print(paths(2, 4))
```

**דוגמה 1**

**פלט:**

```text
15
1
15
```

---

## 80. רקורסיה: מסלולים ברשת קטנה ד

**קוד הפתרון:**

```python
def paths(r, c):
    if r == 0 or c == 0:
        return 1
    return paths(r - 1, c) + paths(r, c - 1)

print(paths(5, 2))
print(paths(0, 6))
print(paths(2, 5))
```

**דוגמה 1**

**פלט:**

```text
21
1
21
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
