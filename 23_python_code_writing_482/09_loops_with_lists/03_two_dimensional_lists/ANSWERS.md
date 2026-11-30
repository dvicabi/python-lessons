# פתרונות לדוגמה | רשימות דו-ממדיות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 41. סיכום שורות א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
sums = []
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 4:
            count += 1
    sums.append(total)
    hits.append(count)
    grand += total
print(sums)
print(hits)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[16, 17, 9]
[2, 2, 1]
42
```

---

## 42. סיכום שורות ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
sums = []
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 5:
            count += 1
    sums.append(total)
    hits.append(count)
    grand += total
print(sums)
print(hits)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[16, 13, 14]
[2, 1, 2]
43
```

---

## 43. סיכום שורות ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
sums = []
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 6:
            count += 1
    sums.append(total)
    hits.append(count)
    grand += total
print(sums)
print(hits)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[17, 15, 12]
[1, 1, 1]
44
```

---

## 44. סיכום שורות ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
sums = []
hits = []
grand = 0
for row in matrix:
    total = 0
    count = 0
    for value in row:
        total += value
        if value >= 7:
            count += 1
    sums.append(total)
    hits.append(count)
    grand += total
print(sums)
print(hits)
print(grand)
```

**דוגמה 1**

**פלט:**

```text
[22, 14, 19]
[2, 1, 2]
55
```

---

## 45. סיכום עמודות א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
sums = []
best = -1
for c in range(len(matrix[0])):
    total = 0
    for r in range(len(matrix)):
        total += matrix[r][c]
    sums.append(total)
    if best == -1 or total > sums[best]:
        best = c
print(sums)
print(best)
```

**דוגמה 1**

**פלט:**

```text
[7, 19, 16]
1
```

---

## 46. סיכום עמודות ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
sums = []
best = -1
for c in range(len(matrix[0])):
    total = 0
    for r in range(len(matrix)):
        total += matrix[r][c]
    sums.append(total)
    if best == -1 or total > sums[best]:
        best = c
print(sums)
print(best)
```

**דוגמה 1**

**פלט:**

```text
[13, 9, 21]
2
```

---

## 47. סיכום עמודות ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
sums = []
best = -1
for c in range(len(matrix[0])):
    total = 0
    for r in range(len(matrix)):
        total += matrix[r][c]
    sums.append(total)
    if best == -1 or total > sums[best]:
        best = c
print(sums)
print(best)
```

**דוגמה 1**

**פלט:**

```text
[14, 22, 8]
1
```

---

## 48. סיכום עמודות ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
sums = []
best = -1
for c in range(len(matrix[0])):
    total = 0
    for r in range(len(matrix)):
        total += matrix[r][c]
    sums.append(total)
    if best == -1 or total > sums[best]:
        best = c
print(sums)
print(best)
```

**דוגמה 1**

**פלט:**

```text
[18, 11, 26]
2
```

---

## 49. מטריצת סימון א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
result = []
count = 0
for row in matrix:
    line = []
    for value in row:
        flag = 0
        if value >= 4:
            flag = 1
            count += 1
        line.append(flag)
    result.append(line)
    print(line)
print(count)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[0, 1, 1]
[0, 1, 1]
[0, 1, 0]
5
[[3, 8, 5], [2, 7, 8], [2, 4, 3]]
```

---

## 50. מטריצת סימון ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
result = []
count = 0
for row in matrix:
    line = []
    for value in row:
        flag = 0
        if value >= 5:
            flag = 1
            count += 1
        line.append(flag)
    result.append(line)
    print(line)
print(count)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[1, 0, 1]
[0, 0, 1]
[0, 1, 1]
5
[[6, 1, 9], [4, 3, 6], [3, 5, 6]]
```

---

## 51. מטריצת סימון ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
result = []
count = 0
for row in matrix:
    line = []
    for value in row:
        flag = 0
        if value >= 6:
            flag = 1
            count += 1
        line.append(flag)
    result.append(line)
    print(line)
print(count)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[0, 1, 0]
[1, 0, 0]
[0, 1, 0]
3
[[2, 11, 4], [8, 5, 2], [4, 6, 2]]
```

---

## 52. מטריצת סימון ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
result = []
count = 0
for row in matrix:
    line = []
    for value in row:
        flag = 0
        if value >= 7:
            flag = 1
            count += 1
        line.append(flag)
    result.append(line)
    print(line)
print(count)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
[1, 0, 1]
[0, 0, 1]
[0, 1, 1]
5
[[7, 3, 12], [6, 1, 7], [5, 7, 7]]
```

---

## 53. אלכסונים ושינוי תאים א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
n = len(matrix)
main = 0
secondary = 0
result = []
for r in range(n):
    line = []
    for c in range(n):
        value = matrix[r][c]
        if r == c:
            main += value
        if r + c == n - 1:
            secondary += value
        if r == c or r + c == n - 1:
            value += 2
        line.append(value)
    result.append(line)
print(main, secondary)
print(result)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
13 14
[[5, 8, 7], [2, 9, 8], [4, 4, 5]]
[[3, 8, 5], [2, 7, 8], [2, 4, 3]]
```

---

## 54. אלכסונים ושינוי תאים ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
n = len(matrix)
main = 0
secondary = 0
result = []
for r in range(n):
    line = []
    for c in range(n):
        value = matrix[r][c]
        if r == c:
            main += value
        if r + c == n - 1:
            secondary += value
        if r == c or r + c == n - 1:
            value += 3
        line.append(value)
    result.append(line)
print(main, secondary)
print(result)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
15 15
[[9, 1, 12], [4, 6, 6], [6, 5, 9]]
[[6, 1, 9], [4, 3, 6], [3, 5, 6]]
```

---

## 55. אלכסונים ושינוי תאים ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
n = len(matrix)
main = 0
secondary = 0
result = []
for r in range(n):
    line = []
    for c in range(n):
        value = matrix[r][c]
        if r == c:
            main += value
        if r + c == n - 1:
            secondary += value
        if r == c or r + c == n - 1:
            value += 4
        line.append(value)
    result.append(line)
print(main, secondary)
print(result)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
9 13
[[6, 11, 8], [8, 9, 2], [8, 6, 6]]
[[2, 11, 4], [8, 5, 2], [4, 6, 2]]
```

---

## 56. אלכסונים ושינוי תאים ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
n = len(matrix)
main = 0
secondary = 0
result = []
for r in range(n):
    line = []
    for c in range(n):
        value = matrix[r][c]
        if r == c:
            main += value
        if r + c == n - 1:
            secondary += value
        if r == c or r + c == n - 1:
            value += 5
        line.append(value)
    result.append(line)
print(main, secondary)
print(result)
print(matrix)
```

**דוגמה 1**

**פלט:**

```text
15 18
[[12, 3, 17], [6, 6, 7], [10, 7, 12]]
[[7, 3, 12], [6, 1, 7], [5, 7, 7]]
```

---

## 57. רצף פנוי בשורה א

**קוד הפתרון:**

```python
matrix = [[3, 8, 5], [2, 7, 8], [2, 4, 3]]
row_index = -1
col_index = -1
for r in range(len(matrix)):
    streak = 0
    for c in range(len(matrix[r])):
        if matrix[r][c] < 4:
            streak += 1
            if streak >= 2 and row_index == -1:
                row_index = r
                col_index = c - 1
        else:
            streak = 0
print(row_index, col_index)
```

**דוגמה 1**

**פלט:**

```text
-1 -1
```

---

## 58. רצף פנוי בשורה ב

**קוד הפתרון:**

```python
matrix = [[6, 1, 9], [4, 3, 6], [3, 5, 6]]
row_index = -1
col_index = -1
for r in range(len(matrix)):
    streak = 0
    for c in range(len(matrix[r])):
        if matrix[r][c] < 5:
            streak += 1
            if streak >= 2 and row_index == -1:
                row_index = r
                col_index = c - 1
        else:
            streak = 0
print(row_index, col_index)
```

**דוגמה 1**

**פלט:**

```text
1 0
```

---

## 59. רצף פנוי בשורה ג

**קוד הפתרון:**

```python
matrix = [[2, 11, 4], [8, 5, 2], [4, 6, 2]]
row_index = -1
col_index = -1
for r in range(len(matrix)):
    streak = 0
    for c in range(len(matrix[r])):
        if matrix[r][c] < 6:
            streak += 1
            if streak >= 2 and row_index == -1:
                row_index = r
                col_index = c - 1
        else:
            streak = 0
print(row_index, col_index)
```

**דוגמה 1**

**פלט:**

```text
1 1
```

---

## 60. רצף פנוי בשורה ד

**קוד הפתרון:**

```python
matrix = [[7, 3, 12], [6, 1, 7], [5, 7, 7]]
row_index = -1
col_index = -1
for r in range(len(matrix)):
    streak = 0
    for c in range(len(matrix[r])):
        if matrix[r][c] < 7:
            streak += 1
            if streak >= 2 and row_index == -1:
                row_index = r
                col_index = c - 1
        else:
            streak = 0
print(row_index, col_index)
```

**דוגמה 1**

**פלט:**

```text
1 0
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
