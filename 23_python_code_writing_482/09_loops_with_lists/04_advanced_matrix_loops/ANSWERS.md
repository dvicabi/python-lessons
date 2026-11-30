# פתרונות לדוגמה | אתגרי מטריצות ולולאות מקוננות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 61. השוואת שורות לפי עמודות א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
counts = []
grand = 0
for i in range(len(matrix)):
    count = 0
    for c in range(len(matrix[i])):
        for j in range(len(matrix)):
            if i != j and matrix[i][c] - matrix[j][c] >= 2:
                count += 1
    counts.append(count)
    grand += count
print(counts)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[2, 3, 0]
5
```

---

## 62. השוואת שורות לפי עמודות ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
counts = []
grand = 0
for i in range(len(matrix)):
    count = 0
    for c in range(len(matrix[i])):
        for j in range(len(matrix)):
            if i != j and matrix[i][c] - matrix[j][c] >= 3:
                count += 1
    counts.append(count)
    grand += count
print(counts)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[3, 0, 1]
4
```

---

## 63. השוואת שורות לפי עמודות ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
counts = []
grand = 0
for i in range(len(matrix)):
    count = 0
    for c in range(len(matrix[i])):
        for j in range(len(matrix)):
            if i != j and matrix[i][c] - matrix[j][c] >= 4:
                count += 1
    counts.append(count)
    grand += count
print(counts)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[2, 2, 0]
4
```

---

## 64. השוואת שורות לפי עמודות ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
counts = []
grand = 0
for i in range(len(matrix)):
    count = 0
    for c in range(len(matrix[i])):
        for j in range(len(matrix)):
            if i != j and matrix[i][c] - matrix[j][c] >= 5:
                count += 1
    counts.append(count)
    grand += count
print(counts)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[2, 0, 1]
3
```

---

## 65. כפל מטריצות א

**קוד הפתרון:**

```python
a = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
b = [[1, 2, 0], [0, 1, 2], [2, 0, 1]]
c = []
diagonal = 0
for i in range(len(a)):
    row = []
    for j in range(len(b[0])):
        value = 0
        for k in range(len(b)):
            value += a[i][k] * b[k][j]
        row.append(value)
        if i == j:
            diagonal += value
    c.append(row)
print(c)
print(diagonal)
```

**דוגמה 1**

**פלט:**

```text
[[13, 14, 21], [18, 11, 22], [8, 8, 11]]
35
```

---

## 66. כפל מטריצות ב

**קוד הפתרון:**

```python
a = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
b = [[1, 3, 0], [0, 1, 3], [3, 0, 1]]
c = []
diagonal = 0
for i in range(len(a)):
    row = []
    for j in range(len(b[0])):
        value = 0
        for k in range(len(b)):
            value += a[i][k] * b[k][j]
        row.append(value)
        if i == j:
            diagonal += value
    c.append(row)
print(c)
print(diagonal)
```

**דוגמה 1**

**פלט:**

```text
[[33, 19, 12], [22, 15, 15], [21, 14, 21]]
69
```

---

## 67. כפל מטריצות ג

**קוד הפתרון:**

```python
a = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
b = [[1, 4, 0], [0, 1, 4], [4, 0, 1]]
c = []
diagonal = 0
for i in range(len(a)):
    row = []
    for j in range(len(b[0])):
        value = 0
        for k in range(len(b)):
            value += a[i][k] * b[k][j]
        row.append(value)
        if i == j:
            diagonal += value
    c.append(row)
print(c)
print(diagonal)
```

**דוגמה 1**

**פלט:**

```text
[[18, 19, 48], [16, 37, 22], [12, 22, 26]]
81
```

---

## 68. כפל מטריצות ד

**קוד הפתרון:**

```python
a = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
b = [[1, 5, 0], [0, 1, 5], [5, 0, 1]]
c = []
diagonal = 0
for i in range(len(a)):
    row = []
    for j in range(len(b[0])):
        value = 0
        for k in range(len(b)):
            value += a[i][k] * b[k][j]
        row.append(value)
        if i == j:
            diagonal += value
    c.append(row)
print(c)
print(diagonal)
```

**דוגמה 1**

**פלט:**

```text
[[67, 38, 27], [41, 31, 12], [40, 32, 42]]
140
```

---

## 69. סריקת רצפים באורכים שונים א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
counts = [0, 0, 0]
for r in range(len(matrix)):
    for length in range(1, 4):
        for start in range(len(matrix[r]) - length + 1):
            total = 0
            for k in range(length):
                total += matrix[r][start + k]
            if total >= 8:
                counts[length - 1] += 1
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[2, 4, 3]
```

---

## 70. סריקת רצפים באורכים שונים ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
counts = [0, 0, 0]
for r in range(len(matrix)):
    for length in range(1, 4):
        for start in range(len(matrix[r]) - length + 1):
            total = 0
            for k in range(length):
                total += matrix[r][start + k]
            if total >= 10:
                counts[length - 1] += 1
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[0, 2, 3]
```

---

## 71. סריקת רצפים באורכים שונים ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
counts = [0, 0, 0]
for r in range(len(matrix)):
    for length in range(1, 4):
        for start in range(len(matrix[r]) - length + 1):
            total = 0
            for k in range(length):
                total += matrix[r][start + k]
            if total >= 12:
                counts[length - 1] += 1
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[0, 3, 3]
```

---

## 72. סריקת רצפים באורכים שונים ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
counts = [0, 0, 0]
for r in range(len(matrix)):
    for length in range(1, 4):
        for start in range(len(matrix[r]) - length + 1):
            total = 0
            for k in range(length):
                total += matrix[r][start + k]
            if total >= 14:
                counts[length - 1] += 1
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[0, 2, 3]
```

---

## 73. השוואת חלונות ריבועיים א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
windows = []
best = -1
for r in range(len(matrix) - 1):
    for c in range(len(matrix[0]) - 1):
        total = 0
        for dr in range(2):
            for dc in range(2):
                total += matrix[r + dr][c + dc]
        windows.append([r, c, total])
        if best == -1 or total > windows[best][2]:
            best = len(windows) - 1
print(windows)
print(windows[best])
```

**דוגמה 1**

**פלט:**

```text
[[0, 0, 20], [0, 1, 28], [1, 0, 15], [1, 1, 22]]
[0, 1, 28]
```

---

## 74. השוואת חלונות ריבועיים ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
windows = []
best = -1
for r in range(len(matrix) - 1):
    for c in range(len(matrix[0]) - 1):
        total = 0
        for dr in range(2):
            for dc in range(2):
                total += matrix[r + dr][c + dc]
        windows.append([r, c, total])
        if best == -1 or total > windows[best][2]:
            best = len(windows) - 1
print(windows)
print(windows[best])
```

**דוגמה 1**

**פלט:**

```text
[[0, 0, 14], [0, 1, 19], [1, 0, 15], [1, 1, 20]]
[1, 1, 20]
```

---

## 75. השוואת חלונות ריבועיים ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
windows = []
best = -1
for r in range(len(matrix) - 1):
    for c in range(len(matrix[0]) - 1):
        total = 0
        for dr in range(2):
            for dc in range(2):
                total += matrix[r + dr][c + dc]
        windows.append([r, c, total])
        if best == -1 or total > windows[best][2]:
            best = len(windows) - 1
print(windows)
print(windows[best])
```

**דוגמה 1**

**פלט:**

```text
[[0, 0, 26], [0, 1, 22], [1, 0, 23], [1, 1, 15]]
[0, 0, 26]
```

---

## 76. השוואת חלונות ריבועיים ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
windows = []
best = -1
for r in range(len(matrix) - 1):
    for c in range(len(matrix[0]) - 1):
        total = 0
        for dr in range(2):
            for dc in range(2):
                total += matrix[r + dr][c + dc]
        windows.append([r, c, total])
        if best == -1 or total > windows[best][2]:
            best = len(windows) - 1
print(windows)
print(windows[best])
```

**דוגמה 1**

**פלט:**

```text
[[0, 0, 17], [0, 1, 23], [1, 0, 19], [1, 1, 22]]
[0, 1, 23]
```

---

## 77. איזון משאבים בין שורות א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
moves = 0
for turn in range(2):
    for c in range(len(matrix[0])):
        high = 0
        low = 0
        for r in range(len(matrix)):
            if matrix[r][c] > matrix[high][c]:
                high = r
            if matrix[r][c] < matrix[low][c]:
                low = r
        if matrix[high][c] - matrix[low][c] >= 2:
            matrix[high][c] -= 1
            matrix[low][c] += 1
            moves += 1
    print(matrix)
print("Moves:", moves)
```

**דוגמה 1**

**פלט:**

```text
[[3, 7, 5], [2, 7, 7], [2, 5, 4]]
[[3, 6, 5], [2, 7, 6], [2, 6, 5]]
Moves: 4
```

---

## 78. איזון משאבים בין שורות ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
moves = 0
for turn in range(3):
    for c in range(len(matrix[0])):
        high = 0
        low = 0
        for r in range(len(matrix)):
            if matrix[r][c] > matrix[high][c]:
                high = r
            if matrix[r][c] < matrix[low][c]:
                low = r
        if matrix[high][c] - matrix[low][c] >= 2:
            matrix[high][c] -= 1
            matrix[low][c] += 1
            moves += 1
    print(matrix)
print("Moves:", moves)
```

**דוגמה 1**

**פלט:**

```text
[[5, 2, 8], [4, 3, 7], [4, 4, 6]]
[[5, 3, 7], [4, 3, 7], [4, 3, 7]]
[[5, 3, 7], [4, 3, 7], [4, 3, 7]]
Moves: 5
```

---

## 79. איזון משאבים בין שורות ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
moves = 0
for turn in range(4):
    for c in range(len(matrix[0])):
        high = 0
        low = 0
        for r in range(len(matrix)):
            if matrix[r][c] > matrix[high][c]:
                high = r
            if matrix[r][c] < matrix[low][c]:
                low = r
        if matrix[high][c] - matrix[low][c] >= 2:
            matrix[high][c] -= 1
            matrix[low][c] += 1
            moves += 1
    print(matrix)
print("Moves:", moves)
```

**דוגמה 1**

**פלט:**

```text
[[3, 10, 3], [7, 6, 3], [4, 6, 2]]
[[4, 9, 3], [6, 7, 3], [4, 6, 2]]
[[5, 8, 3], [5, 7, 3], [4, 7, 2]]
[[5, 8, 3], [5, 7, 3], [4, 7, 2]]
Moves: 7
```

---

## 80. איזון משאבים בין שורות ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
moves = 0
for turn in range(5):
    for c in range(len(matrix[0])):
        high = 0
        low = 0
        for r in range(len(matrix)):
            if matrix[r][c] > matrix[high][c]:
                high = r
            if matrix[r][c] < matrix[low][c]:
                low = r
        if matrix[high][c] - matrix[low][c] >= 2:
            matrix[high][c] -= 1
            matrix[low][c] += 1
            moves += 1
    print(matrix)
print("Moves:", moves)
```

**דוגמה 1**

**פלט:**

```text
[[6, 3, 11], [6, 2, 8], [6, 6, 7]]
[[6, 3, 10], [6, 3, 8], [6, 5, 8]]
[[6, 4, 9], [6, 3, 9], [6, 4, 8]]
[[6, 4, 9], [6, 3, 9], [6, 4, 8]]
[[6, 4, 9], [6, 3, 9], [6, 4, 8]]
Moves: 7
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
