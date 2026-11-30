# פתרונות לדוגמה | לולאות while

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. ספירה מתקדמת: חנות

**קוד הפתרון:**

```python
limit = int(input())
x = 3
count = 0
while x <= limit:
    print(x)
    count += 1
    x += 3
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
12
```

**פלט:**

```text
3
6
9
12
COUNT 4
```

**דוגמה 2: קלט**

```text
2
```

**פלט:**

```text
COUNT 0
```

---

## 02. ספירה מתקדמת: מעבדה

**קוד הפתרון:**

```python
limit = int(input())
x = 2
count = 0
while x <= limit:
    print(x)
    count += 1
    x += 2
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
8
```

**פלט:**

```text
2
4
6
8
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

## 03. ספירה מתקדמת: מחסן

**קוד הפתרון:**

```python
limit = int(input())
x = 4
count = 0
while x <= limit:
    print(x)
    count += 1
    x += 4
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
16
```

**פלט:**

```text
4
8
12
16
COUNT 4
```

**דוגמה 2: קלט**

```text
3
```

**פלט:**

```text
COUNT 0
```

---

## 04. ספירה מתקדמת: חניון

**קוד הפתרון:**

```python
limit = int(input())
x = 5
count = 0
while x <= limit:
    print(x)
    count += 1
    x += 5
print("COUNT", count)
```

**דוגמה 1: קלט**

```text
20
```

**פלט:**

```text
5
10
15
20
COUNT 4
```

**דוגמה 2: קלט**

```text
4
```

**פלט:**

```text
COUNT 0
```

---

## 05. ספירה לאחור: חנות

**קוד הפתרון:**

```python
x = int(input())
while x >= 0:
    print(x)
    x -= 3
print("END", x)
```

**דוגמה 1: קלט**

```text
10
```

**פלט:**

```text
10
7
4
1
END -2
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0
END -3
```

---

## 06. ספירה לאחור: מעבדה

**קוד הפתרון:**

```python
x = int(input())
while x >= 0:
    print(x)
    x -= 2
print("END", x)
```

**דוגמה 1: קלט**

```text
7
```

**פלט:**

```text
7
5
3
1
END -1
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0
END -2
```

---

## 07. ספירה לאחור: מחסן

**קוד הפתרון:**

```python
x = int(input())
while x >= 0:
    print(x)
    x -= 4
print("END", x)
```

**דוגמה 1: קלט**

```text
13
```

**פלט:**

```text
13
9
5
1
END -3
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0
END -4
```

---

## 08. ספירה לאחור: חניון

**קוד הפתרון:**

```python
x = int(input())
while x >= 0:
    print(x)
    x -= 5
print("END", x)
```

**דוגמה 1: קלט**

```text
16
```

**פלט:**

```text
16
11
6
1
END -4
```

**דוגמה 2: קלט**

```text
0
```

**פלט:**

```text
0
END -5
```

---

## 09. צבירת ערכים: חנות

**קוד הפתרון:**

```python
n = int(input())
i = 0
count = 0
total = 0
while i < n:
    value = int(input())
    if value >= 10:
        count += 1
        total += value
    i += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
5
9
10
20
0
11
```

**פלט:**

```text
3 41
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

## 10. צבירת ערכים: מעבדה

**קוד הפתרון:**

```python
n = int(input())
i = 0
count = 0
total = 0
while i < n:
    value = int(input())
    if value >= 6:
        count += 1
        total += value
    i += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
5
5
6
15
0
7
```

**פלט:**

```text
3 28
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

## 11. צבירת ערכים: מחסן

**קוד הפתרון:**

```python
n = int(input())
i = 0
count = 0
total = 0
while i < n:
    value = int(input())
    if value >= 12:
        count += 1
        total += value
    i += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
5
11
12
30
0
13
```

**פלט:**

```text
3 55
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

## 12. צבירת ערכים: חניון

**קוד הפתרון:**

```python
n = int(input())
i = 0
count = 0
total = 0
while i < n:
    value = int(input())
    if value >= 8:
        count += 1
        total += value
    i += 1
print(count, total)
```

**דוגמה 1: קלט**

```text
5
7
8
18
0
9
```

**פלט:**

```text
3 35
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

## 13. הגעה ליעד: חנות

**קוד הפתרון:**

```python
total = int(input())
target = int(input())
steps = 0
while total < target:
    total += 5
    steps += 1
print(steps, total)
```

**דוגמה 1: קלט**

```text
1
15
```

**פלט:**

```text
3 16
```

**דוגמה 2: קלט**

```text
5
5
```

**פלט:**

```text
0 5
```

---

## 14. הגעה ליעד: מעבדה

**קוד הפתרון:**

```python
total = int(input())
target = int(input())
steps = 0
while total < target:
    total += 4
    steps += 1
print(steps, total)
```

**דוגמה 1: קלט**

```text
1
12
```

**פלט:**

```text
3 13
```

**דוגמה 2: קלט**

```text
5
5
```

**פלט:**

```text
0 5
```

---

## 15. הגעה ליעד: מחסן

**קוד הפתרון:**

```python
total = int(input())
target = int(input())
steps = 0
while total < target:
    total += 8
    steps += 1
print(steps, total)
```

**דוגמה 1: קלט**

```text
1
24
```

**פלט:**

```text
3 25
```

**דוגמה 2: קלט**

```text
5
5
```

**פלט:**

```text
0 5
```

---

## 16. הגעה ליעד: חניון

**קוד הפתרון:**

```python
total = int(input())
target = int(input())
steps = 0
while total < target:
    total += 6
    steps += 1
print(steps, total)
```

**דוגמה 1: קלט**

```text
1
18
```

**פלט:**

```text
3 19
```

**דוגמה 2: קלט**

```text
5
5
```

**פלט:**

```text
0 5
```

---

## 17. עיבוד עד סימן סיום: חנות

**קוד הפתרון:**

```python
count = 0
nonnegative = 0
total = 0
value = int(input())
while value != -1:
    count += 1
    if value >= 0:
        nonnegative += 1
        if value % 3 == 0:
            total += value
    value = int(input())
print(count, nonnegative, total)
```

**דוגמה 1: קלט**

```text
3
6
-2
1
0
-1
```

**פלט:**

```text
5 4 9
```

**דוגמה 2: קלט**

```text
-1
```

**פלט:**

```text
0 0 0
```

---

## 18. עיבוד עד סימן סיום: מעבדה

**קוד הפתרון:**

```python
count = 0
nonnegative = 0
total = 0
value = int(input())
while value != -1:
    count += 1
    if value >= 0:
        nonnegative += 1
        if value % 2 == 0:
            total += value
    value = int(input())
print(count, nonnegative, total)
```

**דוגמה 1: קלט**

```text
2
4
-2
1
0
-1
```

**פלט:**

```text
5 4 6
```

**דוגמה 2: קלט**

```text
-1
```

**פלט:**

```text
0 0 0
```

---

## 19. עיבוד עד סימן סיום: מחסן

**קוד הפתרון:**

```python
count = 0
nonnegative = 0
total = 0
value = int(input())
while value != -1:
    count += 1
    if value >= 0:
        nonnegative += 1
        if value % 4 == 0:
            total += value
    value = int(input())
print(count, nonnegative, total)
```

**דוגמה 1: קלט**

```text
4
8
-2
1
0
-1
```

**פלט:**

```text
5 4 12
```

**דוגמה 2: קלט**

```text
-1
```

**פלט:**

```text
0 0 0
```

---

## 20. עיבוד עד סימן סיום: חניון

**קוד הפתרון:**

```python
count = 0
nonnegative = 0
total = 0
value = int(input())
while value != -1:
    count += 1
    if value >= 0:
        nonnegative += 1
        if value % 5 == 0:
            total += value
    value = int(input())
print(count, nonnegative, total)
```

**דוגמה 1: קלט**

```text
5
10
-2
1
0
-1
```

**פלט:**

```text
5 4 15
```

**דוגמה 2: קלט**

```text
-1
```

**פלט:**

```text
0 0 0
```

---

## 21. פירוק ספרות: חנות

**קוד הפתרון:**

```python
number = int(input())
count = 0
hits = 0
total = 0
while number > 0:
    digit = number % 10
    if digit >= 3:
        hits += 1
        total += digit
    count += 1
    number = number // 10
print(count, hits, total)
```

**דוגמה 1: קלט**

```text
58306
```

**פלט:**

```text
5 4 22
```

**דוגמה 2: קלט**

```text
3
```

**פלט:**

```text
1 1 3
```

---

## 22. פירוק ספרות: מעבדה

**קוד הפתרון:**

```python
number = int(input())
count = 0
hits = 0
total = 0
while number > 0:
    digit = number % 10
    if digit >= 2:
        hits += 1
        total += digit
    count += 1
    number = number // 10
print(count, hits, total)
```

**דוגמה 1: קלט**

```text
58306
```

**פלט:**

```text
5 4 22
```

**דוגמה 2: קלט**

```text
2
```

**פלט:**

```text
1 1 2
```

---

## 23. פירוק ספרות: מחסן

**קוד הפתרון:**

```python
number = int(input())
count = 0
hits = 0
total = 0
while number > 0:
    digit = number % 10
    if digit >= 4:
        hits += 1
        total += digit
    count += 1
    number = number // 10
print(count, hits, total)
```

**דוגמה 1: קלט**

```text
58306
```

**פלט:**

```text
5 3 19
```

**דוגמה 2: קלט**

```text
4
```

**פלט:**

```text
1 1 4
```

---

## 24. פירוק ספרות: חניון

**קוד הפתרון:**

```python
number = int(input())
count = 0
hits = 0
total = 0
while number > 0:
    digit = number % 10
    if digit >= 5:
        hits += 1
        total += digit
    count += 1
    number = number // 10
print(count, hits, total)
```

**דוגמה 1: קלט**

```text
58306
```

**פלט:**

```text
5 3 19
```

**דוגמה 2: קלט**

```text
5
```

**פלט:**

```text
1 1 5
```

---

## 25. מלאי מתכלה: חנות

**קוד הפתרון:**

```python
stock = int(input())
n = int(input())
i = 0
ok = 0
while i < n:
    qty = int(input())
    if qty <= stock and qty <= 20:
        stock -= qty
        ok += 1
        print("OK", stock)
    else:
        print("DENIED", stock)
    i += 1
print("Accepted:", ok)
```

**דוגמה 1: קלט**

```text
30
4
21
20
11
10
```

**פלט:**

```text
DENIED 30
OK 10
DENIED 10
OK 0
Accepted: 2
```

**דוגמה 2: קלט**

```text
0
1
1
```

**פלט:**

```text
DENIED 0
Accepted: 0
```

---

## 26. מלאי מתכלה: מעבדה

**קוד הפתרון:**

```python
stock = int(input())
n = int(input())
i = 0
ok = 0
while i < n:
    qty = int(input())
    if qty <= stock and qty <= 15:
        stock -= qty
        ok += 1
        print("OK", stock)
    else:
        print("DENIED", stock)
    i += 1
print("Accepted:", ok)
```

**דוגמה 1: קלט**

```text
21
4
16
15
7
6
```

**פלט:**

```text
DENIED 21
OK 6
DENIED 6
OK 0
Accepted: 2
```

**דוגמה 2: קלט**

```text
0
1
1
```

**פלט:**

```text
DENIED 0
Accepted: 0
```

---

## 27. מלאי מתכלה: מחסן

**קוד הפתרון:**

```python
stock = int(input())
n = int(input())
i = 0
ok = 0
while i < n:
    qty = int(input())
    if qty <= stock and qty <= 30:
        stock -= qty
        ok += 1
        print("OK", stock)
    else:
        print("DENIED", stock)
    i += 1
print("Accepted:", ok)
```

**דוגמה 1: קלט**

```text
42
4
31
30
13
12
```

**פלט:**

```text
DENIED 42
OK 12
DENIED 12
OK 0
Accepted: 2
```

**דוגמה 2: קלט**

```text
0
1
1
```

**פלט:**

```text
DENIED 0
Accepted: 0
```

---

## 28. מלאי מתכלה: חניון

**קוד הפתרון:**

```python
stock = int(input())
n = int(input())
i = 0
ok = 0
while i < n:
    qty = int(input())
    if qty <= stock and qty <= 18:
        stock -= qty
        ok += 1
        print("OK", stock)
    else:
        print("DENIED", stock)
    i += 1
print("Accepted:", ok)
```

**דוגמה 1: קלט**

```text
26
4
19
18
9
8
```

**פלט:**

```text
DENIED 26
OK 8
DENIED 8
OK 0
Accepted: 2
```

**דוגמה 2: קלט**

```text
0
1
1
```

**פלט:**

```text
DENIED 0
Accepted: 0
```

---

## 29. רצף הצלחות: חנות

**קוד הפתרון:**

```python
n = int(input())
i = 0
streak = 0
best = 0
while i < n:
    value = int(input())
    if value >= 10:
        streak += 1
        if streak > best:
            best = streak
    else:
        streak = 0
    i += 1
print(best, streak)
```

**דוגמה 1: קלט**

```text
6
10
11
9
20
20
10
```

**פלט:**

```text
3 3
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

## 30. רצף הצלחות: מעבדה

**קוד הפתרון:**

```python
n = int(input())
i = 0
streak = 0
best = 0
while i < n:
    value = int(input())
    if value >= 6:
        streak += 1
        if streak > best:
            best = streak
    else:
        streak = 0
    i += 1
print(best, streak)
```

**דוגמה 1: קלט**

```text
6
6
7
5
15
15
6
```

**פלט:**

```text
3 3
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

## 31. רצף הצלחות: מחסן

**קוד הפתרון:**

```python
n = int(input())
i = 0
streak = 0
best = 0
while i < n:
    value = int(input())
    if value >= 12:
        streak += 1
        if streak > best:
            best = streak
    else:
        streak = 0
    i += 1
print(best, streak)
```

**דוגמה 1: קלט**

```text
6
12
13
11
30
30
12
```

**פלט:**

```text
3 3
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

## 32. רצף הצלחות: חניון

**קוד הפתרון:**

```python
n = int(input())
i = 0
streak = 0
best = 0
while i < n:
    value = int(input())
    if value >= 8:
        streak += 1
        if streak > best:
            best = streak
    else:
        streak = 0
    i += 1
print(best, streak)
```

**דוגמה 1: קלט**

```text
6
8
9
7
18
18
8
```

**פלט:**

```text
3 3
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

## 33. תור טיפול: חנות

**קוד הפתרון:**

```python
n = int(input())
waiting = int(input())
initial = waiting
arrived = 0
served = 0
i = 0
while i < n:
    incoming = int(input())
    waiting += incoming
    arrived += incoming
    take = waiting
    if take > 3:
        take = 3
    waiting -= take
    served += take
    print(take, waiting)
    i += 1
print("Total:", served)
print("Check:", initial + arrived == served + waiting)
```

**דוגמה 1: קלט**

```text
4
2
4
0
6
1
```

**פלט:**

```text
3 3
3 0
3 3
3 1
Total: 12
Check: True
```

**דוגמה 2: קלט**

```text
1
0
0
```

**פלט:**

```text
0 0
Total: 0
Check: True
```

---

## 34. תור טיפול: מעבדה

**קוד הפתרון:**

```python
n = int(input())
waiting = int(input())
initial = waiting
arrived = 0
served = 0
i = 0
while i < n:
    incoming = int(input())
    waiting += incoming
    arrived += incoming
    take = waiting
    if take > 2:
        take = 2
    waiting -= take
    served += take
    print(take, waiting)
    i += 1
print("Total:", served)
print("Check:", initial + arrived == served + waiting)
```

**דוגמה 1: קלט**

```text
4
2
3
0
4
1
```

**פלט:**

```text
2 3
2 1
2 3
2 2
Total: 8
Check: True
```

**דוגמה 2: קלט**

```text
1
0
0
```

**פלט:**

```text
0 0
Total: 0
Check: True
```

---

## 35. תור טיפול: מחסן

**קוד הפתרון:**

```python
n = int(input())
waiting = int(input())
initial = waiting
arrived = 0
served = 0
i = 0
while i < n:
    incoming = int(input())
    waiting += incoming
    arrived += incoming
    take = waiting
    if take > 4:
        take = 4
    waiting -= take
    served += take
    print(take, waiting)
    i += 1
print("Total:", served)
print("Check:", initial + arrived == served + waiting)
```

**דוגמה 1: קלט**

```text
4
2
5
0
8
1
```

**פלט:**

```text
4 3
3 0
4 4
4 1
Total: 15
Check: True
```

**דוגמה 2: קלט**

```text
1
0
0
```

**פלט:**

```text
0 0
Total: 0
Check: True
```

---

## 36. תור טיפול: חניון

**קוד הפתרון:**

```python
n = int(input())
waiting = int(input())
initial = waiting
arrived = 0
served = 0
i = 0
while i < n:
    incoming = int(input())
    waiting += incoming
    arrived += incoming
    take = waiting
    if take > 5:
        take = 5
    waiting -= take
    served += take
    print(take, waiting)
    i += 1
print("Total:", served)
print("Check:", initial + arrived == served + waiting)
```

**דוגמה 1: קלט**

```text
4
2
6
0
10
1
```

**פלט:**

```text
5 3
3 0
5 5
5 1
Total: 18
Check: True
```

**דוגמה 2: קלט**

```text
1
0
0
```

**פלט:**

```text
0 0
Total: 0
Check: True
```

---

## 37. חיפוש ראשון בתנאי: חנות

**קוד הפתרון:**

```python
n = int(input())
i = 0
first = -1
count = 0
while i < n:
    value = int(input())
    if value >= 10 and value % 3 == 0:
        count += 1
        if first == -1:
            first = i
    i += 1
print(first, count)
```

**דוגמה 1: קלט**

```text
5
1
30
31
33
0
```

**פלט:**

```text
1 2
```

**דוגמה 2: קלט**

```text
3
0
1
2
```

**פלט:**

```text
-1 0
```

---

## 38. חיפוש ראשון בתנאי: מעבדה

**קוד הפתרון:**

```python
n = int(input())
i = 0
first = -1
count = 0
while i < n:
    value = int(input())
    if value >= 6 and value % 2 == 0:
        count += 1
        if first == -1:
            first = i
    i += 1
print(first, count)
```

**דוגמה 1: קלט**

```text
5
1
12
13
14
0
```

**פלט:**

```text
1 2
```

**דוגמה 2: קלט**

```text
3
0
1
2
```

**פלט:**

```text
-1 0
```

---

## 39. חיפוש ראשון בתנאי: מחסן

**קוד הפתרון:**

```python
n = int(input())
i = 0
first = -1
count = 0
while i < n:
    value = int(input())
    if value >= 12 and value % 4 == 0:
        count += 1
        if first == -1:
            first = i
    i += 1
print(first, count)
```

**דוגמה 1: קלט**

```text
5
1
48
49
52
0
```

**פלט:**

```text
1 2
```

**דוגמה 2: קלט**

```text
3
0
1
2
```

**פלט:**

```text
-1 0
```

---

## 40. חיפוש ראשון בתנאי: חניון

**קוד הפתרון:**

```python
n = int(input())
i = 0
first = -1
count = 0
while i < n:
    value = int(input())
    if value >= 8 and value % 5 == 0:
        count += 1
        if first == -1:
            first = i
    i += 1
print(first, count)
```

**דוגמה 1: קלט**

```text
5
1
40
41
45
0
```

**פלט:**

```text
1 2
```

**דוגמה 2: קלט**

```text
3
0
1
2
```

**פלט:**

```text
-1 0
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../README.md)
