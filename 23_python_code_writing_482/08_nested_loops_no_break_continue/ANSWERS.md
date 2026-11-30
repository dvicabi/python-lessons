# פתרונות לדוגמה | לולאות מקוננות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. טבלת מכפלות א

**קוד הפתרון:**

```python
rows = int(input())
cols = int(input())
total = 0
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        value = i * j
        print(i, j, value)
        if value % 2 == 0:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
2
3
```

**פלט:**

```text
1 1 1
1 2 2
1 3 3
2 1 2
2 2 4
2 3 6
TOTAL 14
```

**דוגמה 2: קלט**

```text
1
1
```

**פלט:**

```text
1 1 1
TOTAL 0
```

---

## 02. טבלת מכפלות ב

**קוד הפתרון:**

```python
rows = int(input())
cols = int(input())
total = 0
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        value = i * j
        print(i, j, value)
        if value % 3 == 0:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
3
4
```

**פלט:**

```text
1 1 1
1 2 2
1 3 3
1 4 4
2 1 2
2 2 4
2 3 6
2 4 8
3 1 3
3 2 6
3 3 9
3 4 12
TOTAL 39
```

**דוגמה 2: קלט**

```text
1
1
```

**פלט:**

```text
1 1 1
TOTAL 0
```

---

## 03. טבלת מכפלות ג

**קוד הפתרון:**

```python
rows = int(input())
cols = int(input())
total = 0
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        value = i * j
        print(i, j, value)
        if value % 4 == 0:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
4
5
```

**פלט:**

```text
1 1 1
1 2 2
1 3 3
1 4 4
1 5 5
2 1 2
2 2 4
2 3 6
2 4 8
2 5 10
3 1 3
3 2 6
3 3 9
3 4 12
3 5 15
4 1 4
4 2 8
4 3 12
4 4 16
4 5 20
TOTAL 88
```

**דוגמה 2: קלט**

```text
1
1
```

**פלט:**

```text
1 1 1
TOTAL 0
```

---

## 04. טבלת מכפלות ד

**קוד הפתרון:**

```python
rows = int(input())
cols = int(input())
total = 0
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        value = i * j
        print(i, j, value)
        if value % 5 == 0:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
5
6
```

**פלט:**

```text
1 1 1
1 2 2
1 3 3
1 4 4
1 5 5
1 6 6
2 1 2
2 2 4
2 3 6
2 4 8
2 5 10
2 6 12
3 1 3
3 2 6
3 3 9
3 4 12
3 5 15
3 6 18
4 1 4
4 2 8
4 3 12
4 4 16
4 5 20
4 6 24
5 1 5
5 2 10
5 3 15
5 4 20
5 5 25
5 6 30
TOTAL 155
```

**דוגמה 2: קלט**

```text
1
1
```

**פלט:**

```text
1 1 1
TOTAL 0
```

---

## 05. משולש מספרים א

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i):
        print(i * 2, end=" ")
        count += 1
    print(".")
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
3
```

**פלט:**

```text
2 .
4 4 .
6 6 6 .
COUNT 6
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
COUNT 0
```

---

## 06. משולש מספרים ב

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i):
        print(i * 3, end=" ")
        count += 1
    print(".")
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
4
```

**פלט:**

```text
3 .
6 6 .
9 9 9 .
12 12 12 12 .
COUNT 10
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
COUNT 0
```

---

## 07. משולש מספרים ג

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i):
        print(i * 4, end=" ")
        count += 1
    print(".")
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
5
```

**פלט:**

```text
4 .
8 8 .
12 12 12 .
16 16 16 16 .
20 20 20 20 20 .
COUNT 15
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
COUNT 0
```

---

## 08. משולש מספרים ד

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i):
        print(i * 5, end=" ")
        count += 1
    print(".")
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
6
```

**פלט:**

```text
5 .
10 10 .
15 15 15 .
20 20 20 20 .
25 25 25 25 25 .
30 30 30 30 30 30 .
COUNT 21
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
COUNT 0
```

---

## 09. זוגות חוקיים א

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i + 1, n + 1):
        if (i + j) % 2 == 0:
            print(i, j)
            count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
4
```

**פלט:**

```text
1 3
2 4
COUNT 2
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 10. זוגות חוקיים ב

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i + 1, n + 1):
        if (i + j) % 3 == 0:
            print(i, j)
            count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
5
```

**פלט:**

```text
1 2
1 5
2 4
4 5
COUNT 4
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 11. זוגות חוקיים ג

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i + 1, n + 1):
        if (i + j) % 4 == 0:
            print(i, j)
            count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
6
```

**פלט:**

```text
1 3
2 6
3 5
COUNT 3
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 12. זוגות חוקיים ד

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(1, n + 1):
    for j in range(i + 1, n + 1):
        if (i + j) % 5 == 0:
            print(i, j)
            count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
7
```

**פלט:**

```text
1 4
2 3
3 7
4 6
COUNT 4
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 13. מספרים ראשוניים עד גבול א

**קוד הפתרון:**

```python
n = int(input())
total = 0
for value in range(2, n + 1):
    divisors = 0
    for d in range(1, value + 1):
        if value % d == 0:
            divisors += 1
    if divisors == 2:
        print(value)
        if value >= 3:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
9
```

**פלט:**

```text
2
3
5
7
TOTAL 15
```

**דוגמה 2: קלט**

```text
2
```

**פלט:**

```text
2
TOTAL 0
```

---

## 14. מספרים ראשוניים עד גבול ב

**קוד הפתרון:**

```python
n = int(input())
total = 0
for value in range(2, n + 1):
    divisors = 0
    for d in range(1, value + 1):
        if value % d == 0:
            divisors += 1
    if divisors == 2:
        print(value)
        if value >= 4:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
12
```

**פלט:**

```text
2
3
5
7
11
TOTAL 23
```

**דוגמה 2: קלט**

```text
2
```

**פלט:**

```text
2
TOTAL 0
```

---

## 15. מספרים ראשוניים עד גבול ג

**קוד הפתרון:**

```python
n = int(input())
total = 0
for value in range(2, n + 1):
    divisors = 0
    for d in range(1, value + 1):
        if value % d == 0:
            divisors += 1
    if divisors == 2:
        print(value)
        if value >= 5:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
15
```

**פלט:**

```text
2
3
5
7
11
13
TOTAL 36
```

**דוגמה 2: קלט**

```text
2
```

**פלט:**

```text
2
TOTAL 0
```

---

## 16. מספרים ראשוניים עד גבול ד

**קוד הפתרון:**

```python
n = int(input())
total = 0
for value in range(2, n + 1):
    divisors = 0
    for d in range(1, value + 1):
        if value % d == 0:
            divisors += 1
    if divisors == 2:
        print(value)
        if value >= 6:
            total += value
print("TOTAL", total)
```

**דוגמה 1: קלט**

```text
18
```

**פלט:**

```text
2
3
5
7
11
13
17
TOTAL 48
```

**דוגמה 2: קלט**

```text
2
```

**פלט:**

```text
2
TOTAL 0
```

---

## 17. מדידות לפי משמרת א

**קוד הפתרון:**

```python
shifts = int(input())
count = int(input())
qualified = 0
for i in range(shifts):
    hits = 0
    total = 0
    for j in range(count):
        value = int(input())
        if value >= 3:
            hits += 1
            total += value
    print(i, hits, total)
    if hits >= 2:
        qualified += 1
print("QUALIFIED", qualified)
```

**דוגמה 1: קלט**

```text
2
2
3
4
2
1
```

**פלט:**

```text
0 2 7
1 0 0
QUALIFIED 1
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 0 0
QUALIFIED 0
```

---

## 18. מדידות לפי משמרת ב

**קוד הפתרון:**

```python
shifts = int(input())
count = int(input())
qualified = 0
for i in range(shifts):
    hits = 0
    total = 0
    for j in range(count):
        value = int(input())
        if value >= 4:
            hits += 1
            total += value
    print(i, hits, total)
    if hits >= 3:
        qualified += 1
print("QUALIFIED", qualified)
```

**דוגמה 1: קלט**

```text
2
3
4
5
6
3
2
1
```

**פלט:**

```text
0 3 15
1 0 0
QUALIFIED 1
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 0 0
QUALIFIED 0
```

---

## 19. מדידות לפי משמרת ג

**קוד הפתרון:**

```python
shifts = int(input())
count = int(input())
qualified = 0
for i in range(shifts):
    hits = 0
    total = 0
    for j in range(count):
        value = int(input())
        if value >= 5:
            hits += 1
            total += value
    print(i, hits, total)
    if hits >= 4:
        qualified += 1
print("QUALIFIED", qualified)
```

**דוגמה 1: קלט**

```text
2
4
5
6
7
8
4
3
2
1
```

**פלט:**

```text
0 4 26
1 0 0
QUALIFIED 1
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 0 0
QUALIFIED 0
```

---

## 20. מדידות לפי משמרת ד

**קוד הפתרון:**

```python
shifts = int(input())
count = int(input())
qualified = 0
for i in range(shifts):
    hits = 0
    total = 0
    for j in range(count):
        value = int(input())
        if value >= 6:
            hits += 1
            total += value
    print(i, hits, total)
    if hits >= 5:
        qualified += 1
print("QUALIFIED", qualified)
```

**דוגמה 1: קלט**

```text
2
5
6
7
8
9
10
5
4
3
2
1
```

**פלט:**

```text
0 5 40
1 0 0
QUALIFIED 1
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 0 0
QUALIFIED 0
```

---

## 21. חלוקת עומסים א

**קוד הפתרון:**

```python
n = int(input())
left = int(input())
for i in range(n):
    parts = int(input())
    cost = 0
    for j in range(parts):
        cost += int(input())
    if cost <= left and cost <= 6:
        left -= cost
        print("OK", left)
    else:
        print("NO", left)
print("FINAL", left)
```

**דוגמה 1: קלט**

```text
3
8
2
2
3
1
7
1
1
```

**פלט:**

```text
OK 3
NO 3
OK 2
FINAL 2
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

## 22. חלוקת עומסים ב

**קוד הפתרון:**

```python
n = int(input())
left = int(input())
for i in range(n):
    parts = int(input())
    cost = 0
    for j in range(parts):
        cost += int(input())
    if cost <= left and cost <= 12:
        left -= cost
        print("OK", left)
    else:
        print("NO", left)
print("FINAL", left)
```

**דוגמה 1: קלט**

```text
3
14
2
3
4
1
13
1
1
```

**פלט:**

```text
OK 7
NO 7
OK 6
FINAL 6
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

## 23. חלוקת עומסים ג

**קוד הפתרון:**

```python
n = int(input())
left = int(input())
for i in range(n):
    parts = int(input())
    cost = 0
    for j in range(parts):
        cost += int(input())
    if cost <= left and cost <= 20:
        left -= cost
        print("OK", left)
    else:
        print("NO", left)
print("FINAL", left)
```

**דוגמה 1: קלט**

```text
3
22
2
4
5
1
21
1
1
```

**פלט:**

```text
OK 13
NO 13
OK 12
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

## 24. חלוקת עומסים ד

**קוד הפתרון:**

```python
n = int(input())
left = int(input())
for i in range(n):
    parts = int(input())
    cost = 0
    for j in range(parts):
        cost += int(input())
    if cost <= left and cost <= 30:
        left -= cost
        print("OK", left)
    else:
        print("NO", left)
print("FINAL", left)
```

**דוגמה 1: קלט**

```text
3
32
2
5
6
1
31
1
1
```

**פלט:**

```text
OK 21
NO 21
OK 20
FINAL 20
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

## 25. סריקה במרחב תלת-ממדי א

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(n):
    for j in range(n):
        for k in range(n):
            if (i + j + k) % 2 == 0 and i < k:
                print(i, j, k)
                count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
3
```

**פלט:**

```text
0 0 2
0 1 1
0 2 2
1 1 2
COUNT 4
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 26. סריקה במרחב תלת-ממדי ב

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(n):
    for j in range(n):
        for k in range(n):
            if (i + j + k) % 3 == 0 and i < k:
                print(i, j, k)
                count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
3
```

**פלט:**

```text
0 1 2
0 2 1
1 0 2
COUNT 3
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 27. סריקה במרחב תלת-ממדי ג

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(n):
    for j in range(n):
        for k in range(n):
            if (i + j + k) % 4 == 0 and i < k:
                print(i, j, k)
                count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
3
```

**פלט:**

```text
0 2 2
1 1 2
COUNT 2
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 28. סריקה במרחב תלת-ממדי ד

**קוד הפתרון:**

```python
n = int(input())
count = 0
for i in range(n):
    for j in range(n):
        for k in range(n):
            if (i + j + k) % 5 == 0 and i < k:
                print(i, j, k)
                count += 1
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
3
```

**פלט:**

```text
1 2 2
COUNT 1
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
COUNT 0
```

---

## 29. תכנון מארזים א

**קוד הפתרון:**

```python
target = int(input())
best_a = -1
best_b = -1
best_count = -1
for i in range(11):
    for j in range(11):
        if i * 2 + j * 3 == target:
            count = i + j
            if best_count == -1 or count < best_count:
                best_a = i
                best_b = j
                best_count = count
if best_count == -1:
    print("NONE")
else:
    print(best_a, best_b, best_count)
```

**דוגמה 1: קלט**

```text
6
```

**פלט:**

```text
0 2 2
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
0
```

**פלט:**

```text
0 0 0
```

---

## 30. תכנון מארזים ב

**קוד הפתרון:**

```python
target = int(input())
best_a = -1
best_b = -1
best_count = -1
for i in range(11):
    for j in range(11):
        if i * 3 + j * 4 == target:
            count = i + j
            if best_count == -1 or count < best_count:
                best_a = i
                best_b = j
                best_count = count
if best_count == -1:
    print("NONE")
else:
    print(best_a, best_b, best_count)
```

**דוגמה 1: קלט**

```text
12
```

**פלט:**

```text
0 3 3
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
0
```

**פלט:**

```text
0 0 0
```

---

## 31. תכנון מארזים ג

**קוד הפתרון:**

```python
target = int(input())
best_a = -1
best_b = -1
best_count = -1
for i in range(11):
    for j in range(11):
        if i * 4 + j * 5 == target:
            count = i + j
            if best_count == -1 or count < best_count:
                best_a = i
                best_b = j
                best_count = count
if best_count == -1:
    print("NONE")
else:
    print(best_a, best_b, best_count)
```

**דוגמה 1: קלט**

```text
20
```

**פלט:**

```text
0 4 4
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
0
```

**פלט:**

```text
0 0 0
```

---

## 32. תכנון מארזים ד

**קוד הפתרון:**

```python
target = int(input())
best_a = -1
best_b = -1
best_count = -1
for i in range(11):
    for j in range(11):
        if i * 5 + j * 6 == target:
            count = i + j
            if best_count == -1 or count < best_count:
                best_a = i
                best_b = j
                best_count = count
if best_count == -1:
    print("NONE")
else:
    print(best_a, best_b, best_count)
```

**דוגמה 1: קלט**

```text
30
```

**פלט:**

```text
0 5 5
```

**דוגמה 2: קלט**

```text
1
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
0
```

**פלט:**

```text
0 0 0
```

---

## 33. רצף ימים עם מגבלה א

**קוד הפתרון:**

```python
days = int(input())
events = int(input())
stock = 3
rejected = 0
for day in range(days):
    i = 0
    accepted = 0
    while i < events:
        change = int(input())
        proposed = stock + change
        if proposed >= 0 and proposed <= 6:
            stock = proposed
            accepted += 1
        else:
            rejected += 1
        i += 1
    print(day, stock, accepted)
print("REJECTED", rejected)
```

**דוגמה 1: קלט**

```text
2
3
6
1
-3
2
0
-6
```

**פלט:**

```text
0 1 2
1 3 2
REJECTED 2
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 3 0
REJECTED 0
```

---

## 34. רצף ימים עם מגבלה ב

**קוד הפתרון:**

```python
days = int(input())
events = int(input())
stock = 4
rejected = 0
for day in range(days):
    i = 0
    accepted = 0
    while i < events:
        change = int(input())
        proposed = stock + change
        if proposed >= 0 and proposed <= 12:
            stock = proposed
            accepted += 1
        else:
            rejected += 1
        i += 1
    print(day, stock, accepted)
print("REJECTED", rejected)
```

**דוגמה 1: קלט**

```text
2
3
12
1
-4
3
0
-12
```

**פלט:**

```text
0 1 2
1 4 2
REJECTED 2
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 4 0
REJECTED 0
```

---

## 35. רצף ימים עם מגבלה ג

**קוד הפתרון:**

```python
days = int(input())
events = int(input())
stock = 5
rejected = 0
for day in range(days):
    i = 0
    accepted = 0
    while i < events:
        change = int(input())
        proposed = stock + change
        if proposed >= 0 and proposed <= 20:
            stock = proposed
            accepted += 1
        else:
            rejected += 1
        i += 1
    print(day, stock, accepted)
print("REJECTED", rejected)
```

**דוגמה 1: קלט**

```text
2
3
20
1
-5
4
0
-20
```

**פלט:**

```text
0 1 2
1 5 2
REJECTED 2
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 5 0
REJECTED 0
```

---

## 36. רצף ימים עם מגבלה ד

**קוד הפתרון:**

```python
days = int(input())
events = int(input())
stock = 6
rejected = 0
for day in range(days):
    i = 0
    accepted = 0
    while i < events:
        change = int(input())
        proposed = stock + change
        if proposed >= 0 and proposed <= 30:
            stock = proposed
            accepted += 1
        else:
            rejected += 1
        i += 1
    print(day, stock, accepted)
print("REJECTED", rejected)
```

**דוגמה 1: קלט**

```text
2
3
30
1
-6
5
0
-30
```

**פלט:**

```text
0 1 2
1 6 2
REJECTED 2
```

**דוגמה 2: קלט**

```text
1
0
```

**פלט:**

```text
0 6 0
REJECTED 0
```

---

## 37. בחירת תוכנית משלושה משאבים א

**קוד הפתרון:**

```python
budget = int(input())
best_i = 0
best_j = 0
best_k = 0
best_value = 0
best_cost = 0
for i in range(4):
    for j in range(4):
        for k in range(4):
            cost = i * 2 + j * 3 + k * 5
            value = i * 4 + j * 5 + k * 7
            if cost <= budget:
                if value > best_value or (value == best_value and cost < best_cost):
                    best_i = i
                    best_j = j
                    best_k = k
                    best_value = value
                    best_cost = cost
print(best_i, best_j, best_k)
print(best_value, best_cost)
```

**דוגמה 1: קלט**

```text
6
```

**פלט:**

```text
3 0 0
12 6
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
0 0
```

---

## 38. בחירת תוכנית משלושה משאבים ב

**קוד הפתרון:**

```python
budget = int(input())
best_i = 0
best_j = 0
best_k = 0
best_value = 0
best_cost = 0
for i in range(4):
    for j in range(4):
        for k in range(4):
            cost = i * 3 + j * 4 + k * 7
            value = i * 5 + j * 7 + k * 9
            if cost <= budget:
                if value > best_value or (value == best_value and cost < best_cost):
                    best_i = i
                    best_j = j
                    best_k = k
                    best_value = value
                    best_cost = cost
print(best_i, best_j, best_k)
print(best_value, best_cost)
```

**דוגמה 1: קלט**

```text
12
```

**פלט:**

```text
0 3 0
21 12
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
0 0
```

---

## 39. בחירת תוכנית משלושה משאבים ג

**קוד הפתרון:**

```python
budget = int(input())
best_i = 0
best_j = 0
best_k = 0
best_value = 0
best_cost = 0
for i in range(4):
    for j in range(4):
        for k in range(4):
            cost = i * 4 + j * 5 + k * 9
            value = i * 6 + j * 9 + k * 11
            if cost <= budget:
                if value > best_value or (value == best_value and cost < best_cost):
                    best_i = i
                    best_j = j
                    best_k = k
                    best_value = value
                    best_cost = cost
print(best_i, best_j, best_k)
print(best_value, best_cost)
```

**דוגמה 1: קלט**

```text
20
```

**פלט:**

```text
1 3 0
33 19
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
0 0
```

---

## 40. בחירת תוכנית משלושה משאבים ד

**קוד הפתרון:**

```python
budget = int(input())
best_i = 0
best_j = 0
best_k = 0
best_value = 0
best_cost = 0
for i in range(4):
    for j in range(4):
        for k in range(4):
            cost = i * 5 + j * 6 + k * 11
            value = i * 7 + j * 11 + k * 13
            if cost <= budget:
                if value > best_value or (value == best_value and cost < best_cost):
                    best_i = i
                    best_j = j
                    best_k = k
                    best_value = value
                    best_cost = cost
print(best_i, best_j, best_k)
print(best_value, best_cost)
```

**דוגמה 1: קלט**

```text
30
```

**פלט:**

```text
2 3 0
47 28
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
0 0
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../README.md)
