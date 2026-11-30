# פתרונות לדוגמה | לולאות for

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. טווח בכפולות: חנות

**קוד הפתרון:**

```python
n = int(input())
for i in range(1, n + 1):
    print(i * 3)
print("DONE")
```

**דוגמה 1: קלט**

```text
4
```

**פלט:**

```text
3
6
9
12
DONE
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
DONE
```

---

## 02. טווח בכפולות: מעבדה

**קוד הפתרון:**

```python
n = int(input())
for i in range(1, n + 1):
    print(i * 2)
print("DONE")
```

**דוגמה 1: קלט**

```text
4
```

**פלט:**

```text
2
4
6
8
DONE
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
DONE
```

---

## 03. טווח בכפולות: מחסן

**קוד הפתרון:**

```python
n = int(input())
for i in range(1, n + 1):
    print(i * 4)
print("DONE")
```

**דוגמה 1: קלט**

```text
4
```

**פלט:**

```text
4
8
12
16
DONE
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
DONE
```

---

## 04. טווח בכפולות: חניון

**קוד הפתרון:**

```python
n = int(input())
for i in range(1, n + 1):
    print(i * 5)
print("DONE")
```

**דוגמה 1: קלט**

```text
4
```

**פלט:**

```text
5
10
15
20
DONE
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
DONE
```

---

## 05. סכום טווח: חנות

**קוד הפתרון:**

```python
n = int(input())
total = 0
count = 0
for i in range(1, n + 1):
    if i % 3 == 0:
        total += i
        count += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
16
```

**פלט:**

```text
5 45
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 06. סכום טווח: מעבדה

**קוד הפתרון:**

```python
n = int(input())
total = 0
count = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        total += i
        count += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
11
```

**פלט:**

```text
5 30
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 07. סכום טווח: מחסן

**קוד הפתרון:**

```python
n = int(input())
total = 0
count = 0
for i in range(1, n + 1):
    if i % 4 == 0:
        total += i
        count += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
21
```

**פלט:**

```text
5 60
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 08. סכום טווח: חניון

**קוד הפתרון:**

```python
n = int(input())
total = 0
count = 0
for i in range(1, n + 1):
    if i % 5 == 0:
        total += i
        count += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
26
```

**פלט:**

```text
5 75
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 09. סכום משוקלל: חנות

**קוד הפתרון:**

```python
n = int(input())
total = 0
changed = 0
for i in range(1, n + 1):
    value = int(input())
    if value < 0:
        value = 0
        changed += 1
    total += value * i
print(total, changed)
```

**דוגמה 1: קלט**

```text
4
10
-3
5
20
```

**פלט:**

```text
105 1
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 10. סכום משוקלל לפי זוגיות

**קוד הפתרון:**

```python
n = int(input())
total = 0
count = 0
for i in range(n):
    value = int(input())
    if i % 2 == 0:
        total += value * 2
    else:
        total += value * 3
        count += 1
print(total, count)
```

**דוגמה 1: קלט**

```text
4
6
-2
4
15
```

**פלט:**

```text
59 2
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 11. סכום משוקלל לפי סף

**קוד הפתרון:**

```python
n = int(input())
total = 0
boosted = 0
for i in range(n):
    value = int(input())
    if value >= 12:
        total += 2 * value
        boosted += 1
    else:
        total += value
print(total, boosted)
```

**דוגמה 1: קלט**

```text
4
12
-4
8
30
```

**פלט:**

```text
88 2
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 12. סכום משוקלל הפוך

**קוד הפתרון:**

```python
n = int(input())
total = 0
raw = 0
for i in range(n):
    value = int(input())
    total += value * (n - i)
    raw += value
print(total, raw)
```

**דוגמה 1: קלט**

```text
4
8
-5
6
18
```

**פלט:**

```text
47 27
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 13. קיצון ראשון: חנות

**קוד הפתרון:**

```python
n = int(input())
best = 0
index = -1
hits = 0
for i in range(n):
    value = int(input())
    if index == -1 or value > best:
        best = value
        index = i
    if value >= 10:
        hits += 1
print(best, index, hits)
```

**דוגמה 1: קלט**

```text
4
10
20
20
9
```

**פלט:**

```text
20 1 3
```

**דוגמה 2: קלט**

```text
3
-5
-2
-4
```

**פלט:**

```text
-2 1 0
```

---

## 14. קיצון ראשון: מעבדה

**קוד הפתרון:**

```python
n = int(input())
best = 0
index = -1
hits = 0
for i in range(n):
    value = int(input())
    if index == -1 or value > best:
        best = value
        index = i
    if value >= 6:
        hits += 1
print(best, index, hits)
```

**דוגמה 1: קלט**

```text
4
6
15
15
5
```

**פלט:**

```text
15 1 3
```

**דוגמה 2: קלט**

```text
3
-5
-2
-4
```

**פלט:**

```text
-2 1 0
```

---

## 15. קיצון ראשון: מחסן

**קוד הפתרון:**

```python
n = int(input())
best = 0
index = -1
hits = 0
for i in range(n):
    value = int(input())
    if index == -1 or value > best:
        best = value
        index = i
    if value >= 12:
        hits += 1
print(best, index, hits)
```

**דוגמה 1: קלט**

```text
4
12
30
30
11
```

**פלט:**

```text
30 1 3
```

**דוגמה 2: קלט**

```text
3
-5
-2
-4
```

**פלט:**

```text
-2 1 0
```

---

## 16. קיצון ראשון: חניון

**קוד הפתרון:**

```python
n = int(input())
best = 0
index = -1
hits = 0
for i in range(n):
    value = int(input())
    if index == -1 or value > best:
        best = value
        index = i
    if value >= 8:
        hits += 1
print(best, index, hits)
```

**דוגמה 1: קלט**

```text
4
8
18
18
7
```

**פלט:**

```text
18 1 3
```

**דוגמה 2: קלט**

```text
3
-5
-2
-4
```

**פלט:**

```text
-2 1 0
```

---

## 17. מכפלה מצטברת: חנות

**קוד הפתרון:**

```python
n = int(input())
product = 1
for i in range(1, n + 1):
    product *= i
    print(i, product)
print("FINAL", product * 3)
```

**דוגמה 1: קלט**

```text
5
```

**פלט:**

```text
1 1
2 2
3 6
4 24
5 120
FINAL 360
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 3
```

---

## 18. מכפלה מצטברת: מעבדה

**קוד הפתרון:**

```python
n = int(input())
product = 1
for i in range(1, n + 1):
    product *= i
    print(i, product)
print("FINAL", product * 2)
```

**דוגמה 1: קלט**

```text
5
```

**פלט:**

```text
1 1
2 2
3 6
4 24
5 120
FINAL 240
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 2
```

---

## 19. מכפלה מצטברת: מחסן

**קוד הפתרון:**

```python
n = int(input())
product = 1
for i in range(1, n + 1):
    product *= i
    print(i, product)
print("FINAL", product * 4)
```

**דוגמה 1: קלט**

```text
5
```

**פלט:**

```text
1 1
2 2
3 6
4 24
5 120
FINAL 480
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 4
```

---

## 20. מכפלה מצטברת: חניון

**קוד הפתרון:**

```python
n = int(input())
product = 1
for i in range(1, n + 1):
    product *= i
    print(i, product)
print("FINAL", product * 5)
```

**דוגמה 1: קלט**

```text
5
```

**פלט:**

```text
1 1
2 2
3 6
4 24
5 120
FINAL 600
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 5
```

---

## 21. סכום לסירוגין: חנות

**קוד הפתרון:**

```python
n = int(input())
score = 0
for i in range(n):
    value = int(input())
    if i % 2 == 0:
        score += value * 3
    else:
        score -= value
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
10
3
5
20
```

**פלט:**

```text
30
27
42
22
FINAL 22
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 0
```

---

## 22. סכום לסירוגין: מעבדה

**קוד הפתרון:**

```python
n = int(input())
score = 0
for i in range(n):
    value = int(input())
    if i % 2 == 0:
        score += value * 2
    else:
        score -= value
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
6
2
4
15
```

**פלט:**

```text
12
10
18
3
FINAL 3
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 0
```

---

## 23. סכום לסירוגין: מחסן

**קוד הפתרון:**

```python
n = int(input())
score = 0
for i in range(n):
    value = int(input())
    if i % 2 == 0:
        score += value * 4
    else:
        score -= value
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
12
4
8
30
```

**פלט:**

```text
48
44
76
46
FINAL 46
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 0
```

---

## 24. סכום לסירוגין: חניון

**קוד הפתרון:**

```python
n = int(input())
score = 0
for i in range(n):
    value = int(input())
    if i % 2 == 0:
        score += value * 5
    else:
        score -= value
    print(score)
print("FINAL", score)
```

**דוגמה 1: קלט**

```text
4
8
5
6
18
```

**פלט:**

```text
40
35
65
47
FINAL 47
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
FINAL 0
```

---

## 25. סיווג מדידות: חנות

**קוד הפתרון:**

```python
n = int(input())
a = 0
b = 0
c = 0
for i in range(n):
    value = int(input())
    if value < 10:
        a += 1
    elif value <= 20:
        b += 1
    else:
        c += 1
print(a, b, c)
print(a + b + c == n)
```

**דוגמה 1: קלט**

```text
5
9
10
20
21
0
```

**פלט:**

```text
2 2 1
True
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
True
```

---

## 26. סיווג מדידות: מעבדה

**קוד הפתרון:**

```python
n = int(input())
a = 0
b = 0
c = 0
for i in range(n):
    value = int(input())
    if value < 6:
        a += 1
    elif value <= 15:
        b += 1
    else:
        c += 1
print(a, b, c)
print(a + b + c == n)
```

**דוגמה 1: קלט**

```text
5
5
6
15
16
0
```

**פלט:**

```text
2 2 1
True
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
True
```

---

## 27. סיווג מדידות: מחסן

**קוד הפתרון:**

```python
n = int(input())
a = 0
b = 0
c = 0
for i in range(n):
    value = int(input())
    if value < 12:
        a += 1
    elif value <= 30:
        b += 1
    else:
        c += 1
print(a, b, c)
print(a + b + c == n)
```

**דוגמה 1: קלט**

```text
5
11
12
30
31
0
```

**פלט:**

```text
2 2 1
True
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
True
```

---

## 28. סיווג מדידות: חניון

**קוד הפתרון:**

```python
n = int(input())
a = 0
b = 0
c = 0
for i in range(n):
    value = int(input())
    if value < 8:
        a += 1
    elif value <= 18:
        b += 1
    else:
        c += 1
print(a, b, c)
print(a + b + c == n)
```

**דוגמה 1: קלט**

```text
5
7
8
18
19
0
```

**פלט:**

```text
2 2 1
True
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0 0
True
```

---

## 29. צבירת מלאי מוגבל: חנות

**קוד הפתרון:**

```python
n = int(input())
stock = int(input())
denied = 0
for i in range(n):
    change = int(input())
    proposed = stock + change
    if proposed >= 0 and proposed <= 20:
        stock = proposed
        print("OK", stock)
    else:
        denied += 1
        print("NO", stock)
print(denied, stock)
```

**דוגמה 1: קלט**

```text
4
10
20
10
-20
-1
```

**פלט:**

```text
NO 10
OK 20
OK 0
NO 0
2 0
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
0 0
```

---

## 30. צבירת מלאי מוגבל: מעבדה

**קוד הפתרון:**

```python
n = int(input())
stock = int(input())
denied = 0
for i in range(n):
    change = int(input())
    proposed = stock + change
    if proposed >= 0 and proposed <= 15:
        stock = proposed
        print("OK", stock)
    else:
        denied += 1
        print("NO", stock)
print(denied, stock)
```

**דוגמה 1: קלט**

```text
4
6
15
9
-15
-1
```

**פלט:**

```text
NO 6
OK 15
OK 0
NO 0
2 0
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
0 0
```

---

## 31. צבירת מלאי מוגבל: מחסן

**קוד הפתרון:**

```python
n = int(input())
stock = int(input())
denied = 0
for i in range(n):
    change = int(input())
    proposed = stock + change
    if proposed >= 0 and proposed <= 30:
        stock = proposed
        print("OK", stock)
    else:
        denied += 1
        print("NO", stock)
print(denied, stock)
```

**דוגמה 1: קלט**

```text
4
12
30
18
-30
-1
```

**פלט:**

```text
NO 12
OK 30
OK 0
NO 0
2 0
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
0 0
```

---

## 32. צבירת מלאי מוגבל: חניון

**קוד הפתרון:**

```python
n = int(input())
stock = int(input())
denied = 0
for i in range(n):
    change = int(input())
    proposed = stock + change
    if proposed >= 0 and proposed <= 18:
        stock = proposed
        print("OK", stock)
    else:
        denied += 1
        print("NO", stock)
print(denied, stock)
```

**דוגמה 1: קלט**

```text
4
8
18
10
-18
-1
```

**פלט:**

```text
NO 8
OK 18
OK 0
NO 0
2 0
```

**דוגמה 2: קלט**

```text
0
0
```

**פלט:**

```text
0 0
```

---

## 33. השוואה בין רצפים: חנות

**קוד הפתרון:**

```python
n = int(input())
previous = 0
up = 0
down = 0
same = 0
for i in range(n):
    value = int(input())
    if i > 0:
        if value - previous >= 3:
            up += 1
        elif value < previous:
            down += 1
        elif value == previous:
            same += 1
    previous = value
print(up, down, same)
```

**דוגמה 1: קלט**

```text
5
10
13
14
14
10
```

**פלט:**

```text
1 1 1
```

**דוגמה 2: קלט**

```text
1
4
```

**פלט:**

```text
0 0 0
```

---

## 34. השוואה בין רצפים: מעבדה

**קוד הפתרון:**

```python
n = int(input())
previous = 0
up = 0
down = 0
same = 0
for i in range(n):
    value = int(input())
    if i > 0:
        if value - previous >= 2:
            up += 1
        elif value < previous:
            down += 1
        elif value == previous:
            same += 1
    previous = value
print(up, down, same)
```

**דוגמה 1: קלט**

```text
5
6
8
9
9
6
```

**פלט:**

```text
1 1 1
```

**דוגמה 2: קלט**

```text
1
4
```

**פלט:**

```text
0 0 0
```

---

## 35. השוואה בין רצפים: מחסן

**קוד הפתרון:**

```python
n = int(input())
previous = 0
up = 0
down = 0
same = 0
for i in range(n):
    value = int(input())
    if i > 0:
        if value - previous >= 4:
            up += 1
        elif value < previous:
            down += 1
        elif value == previous:
            same += 1
    previous = value
print(up, down, same)
```

**דוגמה 1: קלט**

```text
5
12
16
17
17
12
```

**פלט:**

```text
1 1 1
```

**דוגמה 2: קלט**

```text
1
4
```

**פלט:**

```text
0 0 0
```

---

## 36. השוואה בין רצפים: חניון

**קוד הפתרון:**

```python
n = int(input())
previous = 0
up = 0
down = 0
same = 0
for i in range(n):
    value = int(input())
    if i > 0:
        if value - previous >= 5:
            up += 1
        elif value < previous:
            down += 1
        elif value == previous:
            same += 1
    previous = value
print(up, down, same)
```

**דוגמה 1: קלט**

```text
5
8
13
14
14
8
```

**פלט:**

```text
1 1 1
```

**דוגמה 2: קלט**

```text
1
4
```

**פלט:**

```text
0 0 0
```

---

## 37. דוח תפעולי: חנות

**קוד הפתרון:**

```python
n = int(input())
total = 0
best = 0
for i in range(n):
    qty = int(input())
    stock = int(input())
    if qty > 0 and qty <= 20 and qty <= stock:
        total += qty
        if qty > best:
            best = qty
        print("OK", stock - qty)
    else:
        print("NO")
print(total, best)
```

**דוגמה 1: קלט**

```text
4
10
10
20
19
20
20
0
9
```

**פלט:**

```text
OK 0
NO
OK 0
NO
30 20
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 38. דוח תפעולי: מעבדה

**קוד הפתרון:**

```python
n = int(input())
total = 0
best = 0
for i in range(n):
    qty = int(input())
    stock = int(input())
    if qty > 0 and qty <= 15 and qty <= stock:
        total += qty
        if qty > best:
            best = qty
        print("OK", stock - qty)
    else:
        print("NO")
print(total, best)
```

**דוגמה 1: קלט**

```text
4
6
6
15
14
15
15
0
9
```

**פלט:**

```text
OK 0
NO
OK 0
NO
21 15
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 39. דוח תפעולי: מחסן

**קוד הפתרון:**

```python
n = int(input())
total = 0
best = 0
for i in range(n):
    qty = int(input())
    stock = int(input())
    if qty > 0 and qty <= 30 and qty <= stock:
        total += qty
        if qty > best:
            best = qty
        print("OK", stock - qty)
    else:
        print("NO")
print(total, best)
```

**דוגמה 1: קלט**

```text
4
12
12
30
29
30
30
0
9
```

**פלט:**

```text
OK 0
NO
OK 0
NO
42 30
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

## 40. דוח תפעולי: חניון

**קוד הפתרון:**

```python
n = int(input())
total = 0
best = 0
for i in range(n):
    qty = int(input())
    stock = int(input())
    if qty > 0 and qty <= 18 and qty <= stock:
        total += qty
        if qty > best:
            best = qty
        print("OK", stock - qty)
    else:
        print("NO")
print(total, best)
```

**דוגמה 1: קלט**

```text
4
8
8
18
17
18
18
0
9
```

**פלט:**

```text
OK 0
NO
OK 0
NO
26 18
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0 0
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../README.md)
