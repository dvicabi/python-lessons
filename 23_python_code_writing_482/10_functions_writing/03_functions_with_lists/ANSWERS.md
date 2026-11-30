# פתרונות לדוגמה | פונקציות עם רשימות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 41. פעולת סינון א

**קוד הפתרון:**

```python
def filter_values(numbers, limit):
    result = []
    for value in numbers:
        if value >= limit:
            result.append(value)
    return result

numbers = [3, 5, 2, 4, 5]
print(filter_values(numbers, 3))
print(filter_values(numbers, 6))
print(filter_values([], 3))
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[3, 5, 4, 5]
[]
[]
[3, 5, 2, 4, 5]
```

---

## 42. פעולת סינון ב

**קוד הפתרון:**

```python
def filter_values(numbers, limit):
    result = []
    for value in numbers:
        if value >= limit:
            result.append(value)
    return result

numbers = [4, 7, 3, 6, 6]
print(filter_values(numbers, 4))
print(filter_values(numbers, 8))
print(filter_values([], 4))
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[4, 7, 6, 6]
[]
[]
[4, 7, 3, 6, 6]
```

---

## 43. פעולת סינון ג

**קוד הפתרון:**

```python
def filter_values(numbers, limit):
    result = []
    for value in numbers:
        if value >= limit:
            result.append(value)
    return result

numbers = [5, 9, 4, 8, 7]
print(filter_values(numbers, 5))
print(filter_values(numbers, 10))
print(filter_values([], 5))
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[5, 9, 8, 7]
[]
[]
[5, 9, 4, 8, 7]
```

---

## 44. פעולת סינון ד

**קוד הפתרון:**

```python
def filter_values(numbers, limit):
    result = []
    for value in numbers:
        if value >= limit:
            result.append(value)
    return result

numbers = [6, 11, 5, 10, 8]
print(filter_values(numbers, 6))
print(filter_values(numbers, 12))
print(filter_values([], 6))
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[6, 11, 10, 8]
[]
[]
[6, 11, 5, 10, 8]
```

---

## 45. עדכון במקום א

**קוד הפתרון:**

```python
def add_bonus(numbers, bonus):
    changed = 0
    for i in range(len(numbers)):
        if i % 2 == 0:
            numbers[i] += bonus
            changed += 1
    return changed

numbers = [3, 5, 2, 4, 5]
print(add_bonus(numbers, 2))
print(numbers)
print(add_bonus([], 2))
```

**דוגמה 1**

**פלט:**

```text
3
[5, 5, 4, 4, 7]
0
```

---

## 46. עדכון במקום ב

**קוד הפתרון:**

```python
def add_bonus(numbers, bonus):
    changed = 0
    for i in range(len(numbers)):
        if i % 2 == 0:
            numbers[i] += bonus
            changed += 1
    return changed

numbers = [4, 7, 3, 6, 6]
print(add_bonus(numbers, 3))
print(numbers)
print(add_bonus([], 3))
```

**דוגמה 1**

**פלט:**

```text
3
[7, 7, 6, 6, 9]
0
```

---

## 47. עדכון במקום ג

**קוד הפתרון:**

```python
def add_bonus(numbers, bonus):
    changed = 0
    for i in range(len(numbers)):
        if i % 2 == 0:
            numbers[i] += bonus
            changed += 1
    return changed

numbers = [5, 9, 4, 8, 7]
print(add_bonus(numbers, 4))
print(numbers)
print(add_bonus([], 4))
```

**דוגמה 1**

**פלט:**

```text
3
[9, 9, 8, 8, 11]
0
```

---

## 48. עדכון במקום ד

**קוד הפתרון:**

```python
def add_bonus(numbers, bonus):
    changed = 0
    for i in range(len(numbers)):
        if i % 2 == 0:
            numbers[i] += bonus
            changed += 1
    return changed

numbers = [6, 11, 5, 10, 8]
print(add_bonus(numbers, 5))
print(numbers)
print(add_bonus([], 5))
```

**דוגמה 1**

**פלט:**

```text
3
[11, 11, 10, 10, 13]
0
```

---

## 49. ספירת מופעים באמצעות פעולות א

**קוד הפתרון:**

```python
def count_value(numbers, target):
    count = 0
    for value in numbers:
        if value == target:
            count += 1
    return count

def summarize(numbers):
    seen = []
    result = []
    for value in numbers:
        if value not in seen:
            seen.append(value)
            result.append([value, count_value(numbers, value)])
    return result

print(summarize([3, 5, 3, 2, 5]))
print(summarize([]))
```

**דוגמה 1**

**פלט:**

```text
[[3, 2], [5, 2], [2, 1]]
[]
```

---

## 50. ספירת מופעים באמצעות פעולות ב

**קוד הפתרון:**

```python
def count_value(numbers, target):
    count = 0
    for value in numbers:
        if value == target:
            count += 1
    return count

def summarize(numbers):
    seen = []
    result = []
    for value in numbers:
        if value not in seen:
            seen.append(value)
            result.append([value, count_value(numbers, value)])
    return result

print(summarize([4, 7, 4, 3, 7]))
print(summarize([]))
```

**דוגמה 1**

**פלט:**

```text
[[4, 2], [7, 2], [3, 1]]
[]
```

---

## 51. ספירת מופעים באמצעות פעולות ג

**קוד הפתרון:**

```python
def count_value(numbers, target):
    count = 0
    for value in numbers:
        if value == target:
            count += 1
    return count

def summarize(numbers):
    seen = []
    result = []
    for value in numbers:
        if value not in seen:
            seen.append(value)
            result.append([value, count_value(numbers, value)])
    return result

print(summarize([5, 9, 5, 4, 9]))
print(summarize([]))
```

**דוגמה 1**

**פלט:**

```text
[[5, 2], [9, 2], [4, 1]]
[]
```

---

## 52. ספירת מופעים באמצעות פעולות ד

**קוד הפתרון:**

```python
def count_value(numbers, target):
    count = 0
    for value in numbers:
        if value == target:
            count += 1
    return count

def summarize(numbers):
    seen = []
    result = []
    for value in numbers:
        if value not in seen:
            seen.append(value)
            result.append([value, count_value(numbers, value)])
    return result

print(summarize([6, 11, 6, 5, 11]))
print(summarize([]))
```

**דוגמה 1**

**פלט:**

```text
[[6, 2], [11, 2], [5, 1]]
[]
```

---

## 53. פעולה על מטריצה א

**קוד הפתרון:**

```python
def row_score(row, limit):
    total = 0
    for value in row:
        if value >= limit:
            total += value
    return total

def matrix_scores(matrix, limit):
    result = []
    for row in matrix:
        result.append(row_score(row, limit))
    return result

matrix = [[3, 5, 2], [5, 2, 3], [2, 3, 5]]
print(matrix_scores(matrix, 3))
print(matrix_scores(matrix, 5))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[8, 8, 8]
[5, 5, 5]
[[3, 5, 2], [5, 2, 3], [2, 3, 5]]
```

---

## 54. פעולה על מטריצה ב

**קוד הפתרון:**

```python
def row_score(row, limit):
    total = 0
    for value in row:
        if value >= limit:
            total += value
    return total

def matrix_scores(matrix, limit):
    result = []
    for row in matrix:
        result.append(row_score(row, limit))
    return result

matrix = [[4, 7, 3], [7, 3, 4], [3, 4, 7]]
print(matrix_scores(matrix, 4))
print(matrix_scores(matrix, 7))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[11, 11, 11]
[7, 7, 7]
[[4, 7, 3], [7, 3, 4], [3, 4, 7]]
```

---

## 55. פעולה על מטריצה ג

**קוד הפתרון:**

```python
def row_score(row, limit):
    total = 0
    for value in row:
        if value >= limit:
            total += value
    return total

def matrix_scores(matrix, limit):
    result = []
    for row in matrix:
        result.append(row_score(row, limit))
    return result

matrix = [[5, 9, 4], [9, 4, 5], [4, 5, 9]]
print(matrix_scores(matrix, 5))
print(matrix_scores(matrix, 9))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[14, 14, 14]
[9, 9, 9]
[[5, 9, 4], [9, 4, 5], [4, 5, 9]]
```

---

## 56. פעולה על מטריצה ד

**קוד הפתרון:**

```python
def row_score(row, limit):
    total = 0
    for value in row:
        if value >= limit:
            total += value
    return total

def matrix_scores(matrix, limit):
    result = []
    for row in matrix:
        result.append(row_score(row, limit))
    return result

matrix = [[6, 11, 5], [11, 5, 6], [5, 6, 11]]
print(matrix_scores(matrix, 6))
print(matrix_scores(matrix, 11))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[17, 17, 17]
[11, 11, 11]
[[6, 11, 5], [11, 5, 6], [5, 6, 11]]
```

---

## 57. העתקה עמוקה ועדכון א

**קוד הפתרון:**

```python
def copy_matrix(matrix):
    result = []
    for row in matrix:
        line = []
        for value in row:
            line.append(value)
        result.append(line)
    return result

def update_diagonal(matrix, bonus):
    result = copy_matrix(matrix)
    for i in range(len(result)):
        result[i][i] += bonus
    return result

matrix = [[3, 5, 2], [5, 2, 3], [2, 3, 5]]
print(update_diagonal(matrix, 2))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[[5, 5, 2], [5, 4, 3], [2, 3, 7]]
[[3, 5, 2], [5, 2, 3], [2, 3, 5]]
```

---

## 58. העתקה עמוקה ועדכון ב

**קוד הפתרון:**

```python
def copy_matrix(matrix):
    result = []
    for row in matrix:
        line = []
        for value in row:
            line.append(value)
        result.append(line)
    return result

def update_diagonal(matrix, bonus):
    result = copy_matrix(matrix)
    for i in range(len(result)):
        result[i][i] += bonus
    return result

matrix = [[4, 7, 3], [7, 3, 4], [3, 4, 7]]
print(update_diagonal(matrix, 3))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[[7, 7, 3], [7, 6, 4], [3, 4, 10]]
[[4, 7, 3], [7, 3, 4], [3, 4, 7]]
```

---

## 59. העתקה עמוקה ועדכון ג

**קוד הפתרון:**

```python
def copy_matrix(matrix):
    result = []
    for row in matrix:
        line = []
        for value in row:
            line.append(value)
        result.append(line)
    return result

def update_diagonal(matrix, bonus):
    result = copy_matrix(matrix)
    for i in range(len(result)):
        result[i][i] += bonus
    return result

matrix = [[5, 9, 4], [9, 4, 5], [4, 5, 9]]
print(update_diagonal(matrix, 4))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[[9, 9, 4], [9, 8, 5], [4, 5, 13]]
[[5, 9, 4], [9, 4, 5], [4, 5, 9]]
```

---

## 60. העתקה עמוקה ועדכון ד

**קוד הפתרון:**

```python
def copy_matrix(matrix):
    result = []
    for row in matrix:
        line = []
        for value in row:
            line.append(value)
        result.append(line)
    return result

def update_diagonal(matrix, bonus):
    result = copy_matrix(matrix)
    for i in range(len(result)):
        result[i][i] += bonus
    return result

matrix = [[6, 11, 5], [11, 5, 6], [5, 6, 11]]
print(update_diagonal(matrix, 5))
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[[11, 11, 5], [11, 10, 6], [5, 6, 16]]
[[6, 11, 5], [11, 5, 6], [5, 6, 11]]
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
