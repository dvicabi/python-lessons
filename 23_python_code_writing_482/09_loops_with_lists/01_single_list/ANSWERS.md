# פתרונות לדוגמה | לולאות עם רשימה אחת

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. סינון וצבירה א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
filtered = []
total = 0
for value in numbers:
    if value >= 4:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

**דוגמה 1**

**פלט:**

```text
[8, 5, 7, 8]
4 28
```

---

## 02. סינון וצבירה ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
filtered = []
total = 0
for value in numbers:
    if value >= 5:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

**דוגמה 1**

**פלט:**

```text
[6, 9, 6]
3 21
```

---

## 03. סינון וצבירה ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
filtered = []
total = 0
for value in numbers:
    if value >= 6:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

**דוגמה 1**

**פלט:**

```text
[11, 8]
2 19
```

---

## 04. סינון וצבירה ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
filtered = []
total = 0
for value in numbers:
    if value >= 7:
        filtered.append(value)
        total += value
print(filtered)
print(len(filtered), total)
```

**דוגמה 1**

**פלט:**

```text
[7, 12, 7]
3 26
```

---

## 05. עדכון לפי אינדקס א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
result = []
for i in range(len(numbers)):
    if i % 2 == 0:
        result.append(numbers[i] * 2)
    else:
        result.append(numbers[i] - 4)
print(numbers)
print(result)
```

**דוגמה 1**

**פלט:**

```text
[3, 8, 5, 2, 7, 8]
[6, 4, 10, -2, 14, 4]
```

---

## 06. עדכון לפי אינדקס ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
result = []
for i in range(len(numbers)):
    if i % 2 == 0:
        result.append(numbers[i] * 3)
    else:
        result.append(numbers[i] - 5)
print(numbers)
print(result)
```

**דוגמה 1**

**פלט:**

```text
[6, 1, 9, 4, 3, 6]
[18, -4, 27, -1, 9, 1]
```

---

## 07. עדכון לפי אינדקס ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
result = []
for i in range(len(numbers)):
    if i % 2 == 0:
        result.append(numbers[i] * 4)
    else:
        result.append(numbers[i] - 6)
print(numbers)
print(result)
```

**דוגמה 1**

**פלט:**

```text
[2, 11, 4, 8, 5, 2]
[8, 5, 16, 2, 20, -4]
```

---

## 08. עדכון לפי אינדקס ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
result = []
for i in range(len(numbers)):
    if i % 2 == 0:
        result.append(numbers[i] * 5)
    else:
        result.append(numbers[i] - 7)
print(numbers)
print(result)
```

**דוגמה 1**

**פלט:**

```text
[7, 3, 12, 6, 1, 7]
[35, -4, 60, -1, 5, 0]
```

---

## 09. שיא וערך ראשון א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
index = -1
best = 0
count = 0
for i in range(len(numbers)):
    if index == -1 or numbers[i] > best:
        index = i
        best = numbers[i]
        count = 1
    elif numbers[i] == best:
        count += 1
if index == -1:
    print("EMPTY")
else:
    print(best, index, count)
```

**דוגמה 1**

**פלט:**

```text
8 1 2
```

---

## 10. שיא וערך ראשון ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
index = -1
best = 0
count = 0
for i in range(len(numbers)):
    if index == -1 or numbers[i] > best:
        index = i
        best = numbers[i]
        count = 1
    elif numbers[i] == best:
        count += 1
if index == -1:
    print("EMPTY")
else:
    print(best, index, count)
```

**דוגמה 1**

**פלט:**

```text
9 2 1
```

---

## 11. שיא וערך ראשון ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
index = -1
best = 0
count = 0
for i in range(len(numbers)):
    if index == -1 or numbers[i] > best:
        index = i
        best = numbers[i]
        count = 1
    elif numbers[i] == best:
        count += 1
if index == -1:
    print("EMPTY")
else:
    print(best, index, count)
```

**דוגמה 1**

**פלט:**

```text
11 1 1
```

---

## 12. שיא וערך ראשון ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
index = -1
best = 0
count = 0
for i in range(len(numbers)):
    if index == -1 or numbers[i] > best:
        index = i
        best = numbers[i]
        count = 1
    elif numbers[i] == best:
        count += 1
if index == -1:
    print("EMPTY")
else:
    print(best, index, count)
```

**דוגמה 1**

**פלט:**

```text
12 2 1
```

---

## 13. סכום רץ עם תקרה א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
left = 12
history = []
denied = []
for i in range(len(numbers)):
    if numbers[i] <= left:
        left -= numbers[i]
    else:
        denied.append(i)
    history.append(left)
print(history)
print(denied)
print(left)
```

**דוגמה 1**

**פלט:**

```text
[9, 1, 1, 1, 1, 1]
[2, 3, 4, 5]
1
```

---

## 14. סכום רץ עם תקרה ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
left = 15
history = []
denied = []
for i in range(len(numbers)):
    if numbers[i] <= left:
        left -= numbers[i]
    else:
        denied.append(i)
    history.append(left)
print(history)
print(denied)
print(left)
```

**דוגמה 1**

**פלט:**

```text
[9, 8, 8, 4, 1, 1]
[2, 5]
1
```

---

## 15. סכום רץ עם תקרה ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
left = 18
history = []
denied = []
for i in range(len(numbers)):
    if numbers[i] <= left:
        left -= numbers[i]
    else:
        denied.append(i)
    history.append(left)
print(history)
print(denied)
print(left)
```

**דוגמה 1**

**פלט:**

```text
[16, 5, 1, 1, 1, 1]
[3, 4, 5]
1
```

---

## 16. סכום רץ עם תקרה ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
left = 21
history = []
denied = []
for i in range(len(numbers)):
    if numbers[i] <= left:
        left -= numbers[i]
    else:
        denied.append(i)
    history.append(left)
print(history)
print(denied)
print(left)
```

**דוגמה 1**

**פלט:**

```text
[14, 11, 11, 5, 4, 4]
[2, 5]
4
```

---

## 17. רצף ערכים מתאימים א

**קוד הפתרון:**

```python
numbers = [3, 8, 5, 2, 7, 8]
streak = 0
best = 0
first = -1
history = []
for i in range(len(numbers)):
    if numbers[i] >= 4:
        streak += 1
        if streak > best:
            best = streak
            first = i - streak + 1
    else:
        streak = 0
    history.append(streak)
print(best, first)
print(history)
```

**דוגמה 1**

**פלט:**

```text
2 1
[0, 1, 2, 0, 1, 2]
```

---

## 18. רצף ערכים מתאימים ב

**קוד הפתרון:**

```python
numbers = [6, 1, 9, 4, 3, 6]
streak = 0
best = 0
first = -1
history = []
for i in range(len(numbers)):
    if numbers[i] >= 5:
        streak += 1
        if streak > best:
            best = streak
            first = i - streak + 1
    else:
        streak = 0
    history.append(streak)
print(best, first)
print(history)
```

**דוגמה 1**

**פלט:**

```text
1 0
[1, 0, 1, 0, 0, 1]
```

---

## 19. רצף ערכים מתאימים ג

**קוד הפתרון:**

```python
numbers = [2, 11, 4, 8, 5, 2]
streak = 0
best = 0
first = -1
history = []
for i in range(len(numbers)):
    if numbers[i] >= 6:
        streak += 1
        if streak > best:
            best = streak
            first = i - streak + 1
    else:
        streak = 0
    history.append(streak)
print(best, first)
print(history)
```

**דוגמה 1**

**פלט:**

```text
1 1
[0, 1, 0, 1, 0, 0]
```

---

## 20. רצף ערכים מתאימים ד

**קוד הפתרון:**

```python
numbers = [7, 3, 12, 6, 1, 7]
streak = 0
best = 0
first = -1
history = []
for i in range(len(numbers)):
    if numbers[i] >= 7:
        streak += 1
        if streak > best:
            best = streak
            first = i - streak + 1
    else:
        streak = 0
    history.append(streak)
print(best, first)
print(history)
```

**דוגמה 1**

**פלט:**

```text
1 0
[1, 0, 1, 0, 0, 1]
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../../README.md)
