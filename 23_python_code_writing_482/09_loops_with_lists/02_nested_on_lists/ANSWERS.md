# פתרונות לדוגמה | לולאות מקוננות על רשימות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 21. סכום זוגות א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
pairs = []
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] >= 6:
            pairs.append([i, j])
print(pairs)
print(len(pairs))
```

**דוגמה 1**

**פלט:**

```text
[[0, 1], [0, 2], [0, 4], [0, 5], [1, 2], [1, 3], [1, 4], [1, 5], [2, 3], [2, 4], [2, 5], [3, 4], [3, 5], [4, 5]]
14
```

---

## 22. סכום זוגות ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
pairs = []
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] >= 8:
            pairs.append([i, j])
print(pairs)
print(len(pairs))
```

**דוגמה 1**

**פלט:**

```text
[[0, 2], [0, 3], [0, 4], [0, 5], [1, 2], [2, 3], [2, 4], [2, 5], [3, 5], [4, 5]]
10
```

---

## 23. סכום זוגות ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
pairs = []
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] >= 10:
            pairs.append([i, j])
print(pairs)
print(len(pairs))
```

**דוגמה 1**

**פלט:**

```text
[[0, 1], [0, 3], [1, 2], [1, 3], [1, 4], [1, 5], [2, 3], [3, 4], [3, 5]]
9
```

---

## 24. סכום זוגות ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
pairs = []
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] >= 12:
            pairs.append([i, j])
print(pairs)
print(len(pairs))
```

**דוגמה 1**

**פלט:**

```text
[[0, 2], [0, 3], [0, 5], [1, 2], [2, 3], [2, 4], [2, 5], [3, 5]]
8
```

---

## 25. הסרת כפילויות ושכיחות א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
unique = []
counts = []
for value in numbers:
    if value not in unique:
        unique.append(value)
        count = 0
        for candidate in numbers:
            if candidate == value:
                count += 1
        counts.append(count)
print(unique)
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[3, 8, 5, 2, 7]
[1, 2, 1, 1, 1]
```

---

## 26. הסרת כפילויות ושכיחות ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
unique = []
counts = []
for value in numbers:
    if value not in unique:
        unique.append(value)
        count = 0
        for candidate in numbers:
            if candidate == value:
                count += 1
        counts.append(count)
print(unique)
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[6, 1, 9, 4, 3]
[2, 1, 1, 1, 1]
```

---

## 27. הסרת כפילויות ושכיחות ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
unique = []
counts = []
for value in numbers:
    if value not in unique:
        unique.append(value)
        count = 0
        for candidate in numbers:
            if candidate == value:
                count += 1
        counts.append(count)
print(unique)
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[2, 11, 4, 8, 5]
[2, 1, 1, 1, 1]
```

---

## 28. הסרת כפילויות ושכיחות ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
unique = []
counts = []
for value in numbers:
    if value not in unique:
        unique.append(value)
        count = 0
        for candidate in numbers:
            if candidate == value:
                count += 1
        counts.append(count)
print(unique)
print(counts)
```

**דוגמה 1**

**פלט:**

```text
[7, 3, 12, 6, 1]
[2, 1, 1, 1, 1]
```

---

## 29. חיתוך שתי רשימות א

**קוד הפתרון:**

```python
a = [3, 8, 5, 2, 7, 8]
b = [2, 3, 4, 5]
common = []
missing = 0
for value in a:
    found = False
    for other in b:
        if value == other:
            found = True
    if found:
        if value not in common:
            common.append(value)
    else:
        missing += 1
print(common)
print(missing)
```

**דוגמה 1**

**פלט:**

```text
[3, 5, 2]
3
```

---

## 30. חיתוך שתי רשימות ב

**קוד הפתרון:**

```python
a = [6, 1, 9, 4, 3, 6]
b = [3, 6, 5, 9]
common = []
missing = 0
for value in a:
    found = False
    for other in b:
        if value == other:
            found = True
    if found:
        if value not in common:
            common.append(value)
    else:
        missing += 1
print(common)
print(missing)
```

**דוגמה 1**

**פלט:**

```text
[6, 9, 3]
2
```

---

## 31. חיתוך שתי רשימות ג

**קוד הפתרון:**

```python
a = [2, 11, 4, 8, 5, 2]
b = [4, 2, 6, 4]
common = []
missing = 0
for value in a:
    found = False
    for other in b:
        if value == other:
            found = True
    if found:
        if value not in common:
            common.append(value)
    else:
        missing += 1
print(common)
print(missing)
```

**דוגמה 1**

**פלט:**

```text
[2, 4]
3
```

---

## 32. חיתוך שתי רשימות ד

**קוד הפתרון:**

```python
a = [7, 3, 12, 6, 1, 7]
b = [5, 7, 7, 12]
common = []
missing = 0
for value in a:
    found = False
    for other in b:
        if value == other:
            found = True
    if found:
        if value not in common:
            common.append(value)
    else:
        missing += 1
print(common)
print(missing)
```

**דוגמה 1**

**פלט:**

```text
[7, 12]
3
```

---

## 33. דירוג אינדקסים יציב א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
ranking = []
for turn in range(len(numbers)):
    best = -1
    for i in range(len(numbers)):
        if i not in ranking and (best == -1 or numbers[i] > numbers[best]):
            best = i
    ranking.append(best)
ordered = []
for i in ranking:
    ordered.append(numbers[i])
print(ranking)
print(ordered)
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[1, 5, 4, 2, 0, 3]
[8, 8, 7, 5, 3, 2]
[3, 8, 5, 2, 7, 8]
```

---

## 34. דירוג אינדקסים יציב ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
ranking = []
for turn in range(len(numbers)):
    best = -1
    for i in range(len(numbers)):
        if i not in ranking and (best == -1 or numbers[i] > numbers[best]):
            best = i
    ranking.append(best)
ordered = []
for i in ranking:
    ordered.append(numbers[i])
print(ranking)
print(ordered)
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[2, 0, 5, 3, 4, 1]
[9, 6, 6, 4, 3, 1]
[6, 1, 9, 4, 3, 6]
```

---

## 35. דירוג אינדקסים יציב ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
ranking = []
for turn in range(len(numbers)):
    best = -1
    for i in range(len(numbers)):
        if i not in ranking and (best == -1 or numbers[i] > numbers[best]):
            best = i
    ranking.append(best)
ordered = []
for i in ranking:
    ordered.append(numbers[i])
print(ranking)
print(ordered)
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[1, 3, 4, 2, 0, 5]
[11, 8, 5, 4, 2, 2]
[2, 11, 4, 8, 5, 2]
```

---

## 36. דירוג אינדקסים יציב ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
ranking = []
for turn in range(len(numbers)):
    best = -1
    for i in range(len(numbers)):
        if i not in ranking and (best == -1 or numbers[i] > numbers[best]):
            best = i
    ranking.append(best)
ordered = []
for i in ranking:
    ordered.append(numbers[i])
print(ranking)
print(ordered)
print(numbers)
```

**דוגמה 1**

**פלט:**

```text
[2, 0, 5, 3, 1, 4]
[12, 7, 7, 6, 3, 1]
[7, 3, 12, 6, 1, 7]
```

---

## 37. הקצאת משימות א

**קוד הפתרון:**

```python
needs = [3, 8, 5, 2, 7, 8]
free = [8, 10, 6]
assigned = []
for need in needs:
    best = -1
    for j in range(len(free)):
        if free[j] >= need and (best == -1 or free[j] < free[best]):
            best = j
    if best != -1:
        free[best] -= need
    assigned.append(best)
print(assigned)
print(free)
```

**דוגמה 1**

**פלט:**

```text
[2, 0, 1, 2, -1, -1]
[0, 5, 1]
```

---

## 38. הקצאת משימות ב

**קוד הפתרון:**

```python
needs = [6, 1, 9, 4, 3, 6]
free = [9, 11, 7]
assigned = []
for need in needs:
    best = -1
    for j in range(len(free)):
        if free[j] >= need and (best == -1 or free[j] < free[best]):
            best = j
    if best != -1:
        free[best] -= need
    assigned.append(best)
print(assigned)
print(free)
```

**דוגמה 1**

**פלט:**

```text
[2, 2, 0, 1, 1, -1]
[0, 4, 0]
```

---

## 39. הקצאת משימות ג

**קוד הפתרון:**

```python
needs = [2, 11, 4, 8, 5, 2]
free = [10, 12, 8]
assigned = []
for need in needs:
    best = -1
    for j in range(len(free)):
        if free[j] >= need and (best == -1 or free[j] < free[best]):
            best = j
    if best != -1:
        free[best] -= need
    assigned.append(best)
print(assigned)
print(free)
```

**דוגמה 1**

**פלט:**

```text
[2, 1, 2, 0, -1, 0]
[0, 1, 2]
```

---

## 40. הקצאת משימות ד

**קוד הפתרון:**

```python
needs = [7, 3, 12, 6, 1, 7]
free = [11, 13, 9]
assigned = []
for need in needs:
    best = -1
    for j in range(len(free)):
        if free[j] >= need and (best == -1 or free[j] < free[best]):
            best = j
    if best != -1:
        free[best] -= need
    assigned.append(best)
print(assigned)
print(free)
```

**דוגמה 1**

**פלט:**

```text
[2, 0, 1, 0, 1, -1]
[2, 0, 2]
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
