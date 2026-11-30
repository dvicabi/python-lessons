# פתרונות לדוגמה | תנאים ופעולות לוגיות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. בדיקת סף: חנות

**קוד הפתרון:**

```python
x = int(input())
if x >= 10:
    print("ACCEPT")
else:
    print("DENIED")
print("Gap:", x - 10)
```

**דוגמה 1: קלט**

```text
10
```

**פלט:**

```text
ACCEPT
Gap: 0
```

**דוגמה 2: קלט**

```text
9
```

**פלט:**

```text
DENIED
Gap: -1
```

---

## 02. בדיקת סף: מעבדה

**קוד הפתרון:**

```python
x = int(input())
if x >= 6:
    print("ACCEPT")
else:
    print("DENIED")
print("Gap:", x - 6)
```

**דוגמה 1: קלט**

```text
6
```

**פלט:**

```text
ACCEPT
Gap: 0
```

**דוגמה 2: קלט**

```text
5
```

**פלט:**

```text
DENIED
Gap: -1
```

---

## 03. בדיקת סף: מחסן

**קוד הפתרון:**

```python
x = int(input())
if x >= 12:
    print("ACCEPT")
else:
    print("DENIED")
print("Gap:", x - 12)
```

**דוגמה 1: קלט**

```text
12
```

**פלט:**

```text
ACCEPT
Gap: 0
```

**דוגמה 2: קלט**

```text
11
```

**פלט:**

```text
DENIED
Gap: -1
```

---

## 04. בדיקת סף: חניון

**קוד הפתרון:**

```python
x = int(input())
if x >= 8:
    print("ACCEPT")
else:
    print("DENIED")
print("Gap:", x - 8)
```

**דוגמה 1: קלט**

```text
8
```

**פלט:**

```text
ACCEPT
Gap: 0
```

**דוגמה 2: קלט**

```text
7
```

**פלט:**

```text
DENIED
Gap: -1
```

---

## 05. טווח חוקי: חנות

**קוד הפתרון:**

```python
value = int(input())
if value < 10:
    print("LOW")
elif value <= 20:
    print("OK")
else:
    print("HIGH")
```

**דוגמה 1: קלט**

```text
20
```

**פלט:**

```text
OK
```

**דוגמה 2: קלט**

```text
21
```

**פלט:**

```text
HIGH
```

**דוגמה 3: קלט**

```text
9
```

**פלט:**

```text
LOW
```

---

## 06. טווח חוקי: מעבדה

**קוד הפתרון:**

```python
value = int(input())
if value < 6:
    print("LOW")
elif value <= 15:
    print("OK")
else:
    print("HIGH")
```

**דוגמה 1: קלט**

```text
15
```

**פלט:**

```text
OK
```

**דוגמה 2: קלט**

```text
16
```

**פלט:**

```text
HIGH
```

**דוגמה 3: קלט**

```text
5
```

**פלט:**

```text
LOW
```

---

## 07. טווח חוקי: מחסן

**קוד הפתרון:**

```python
value = int(input())
if value < 12:
    print("LOW")
elif value <= 30:
    print("OK")
else:
    print("HIGH")
```

**דוגמה 1: קלט**

```text
30
```

**פלט:**

```text
OK
```

**דוגמה 2: קלט**

```text
31
```

**פלט:**

```text
HIGH
```

**דוגמה 3: קלט**

```text
11
```

**פלט:**

```text
LOW
```

---

## 08. טווח חוקי: חניון

**קוד הפתרון:**

```python
value = int(input())
if value < 8:
    print("LOW")
elif value <= 18:
    print("OK")
else:
    print("HIGH")
```

**דוגמה 1: קלט**

```text
18
```

**פלט:**

```text
OK
```

**דוגמה 2: קלט**

```text
19
```

**פלט:**

```text
HIGH
```

**דוגמה 3: קלט**

```text
7
```

**פלט:**

```text
LOW
```

---

## 09. חלוקה עם כלל כפול: חנות

**קוד הפתרון:**

```python
n = int(input())
a = n % 5 == 0
b = n % 3 == 0
if a and b:
    print("BOTH")
elif a:
    print("FIRST")
elif b:
    print("SECOND")
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
15
```

**פלט:**

```text
BOTH
```

**דוגמה 2: קלט**

```text
5
```

**פלט:**

```text
FIRST
```

**דוגמה 3: קלט**

```text
1
```

**פלט:**

```text
NONE
```

---

## 10. חלוקה עם כלל כפול: מעבדה

**קוד הפתרון:**

```python
n = int(input())
a = n % 4 == 0
b = n % 2 == 0
if a and b:
    print("BOTH")
elif a:
    print("FIRST")
elif b:
    print("SECOND")
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
8
```

**פלט:**

```text
BOTH
```

**דוגמה 2: קלט**

```text
4
```

**פלט:**

```text
BOTH
```

**דוגמה 3: קלט**

```text
1
```

**פלט:**

```text
NONE
```

---

## 11. חלוקה עם כלל כפול: מחסן

**קוד הפתרון:**

```python
n = int(input())
a = n % 8 == 0
b = n % 4 == 0
if a and b:
    print("BOTH")
elif a:
    print("FIRST")
elif b:
    print("SECOND")
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
32
```

**פלט:**

```text
BOTH
```

**דוגמה 2: קלט**

```text
8
```

**פלט:**

```text
BOTH
```

**דוגמה 3: קלט**

```text
1
```

**פלט:**

```text
NONE
```

---

## 12. חלוקה עם כלל כפול: חניון

**קוד הפתרון:**

```python
n = int(input())
a = n % 6 == 0
b = n % 5 == 0
if a and b:
    print("BOTH")
elif a:
    print("FIRST")
elif b:
    print("SECOND")
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
30
```

**פלט:**

```text
BOTH
```

**דוגמה 2: קלט**

```text
6
```

**פלט:**

```text
FIRST
```

**דוגמה 3: קלט**

```text
1
```

**פלט:**

```text
NONE
```

---

## 13. הנחה לפי כמות: חנות

**קוד הפתרון:**

```python
price = int(input())
qty = int(input())
gross = price * qty
discount = 0
if qty >= 10:
    discount = 5
if discount > gross:
    discount = gross
print(gross, discount, gross - discount)
```

**דוגמה 1: קלט**

```text
5
10
```

**פלט:**

```text
50 5 45
```

**דוגמה 2: קלט**

```text
5
9
```

**פלט:**

```text
45 0 45
```

---

## 14. הנחה לפי כמות: מעבדה

**קוד הפתרון:**

```python
price = int(input())
qty = int(input())
gross = price * qty
discount = 0
if qty >= 6:
    discount = 4
if discount > gross:
    discount = gross
print(gross, discount, gross - discount)
```

**דוגמה 1: קלט**

```text
5
6
```

**פלט:**

```text
30 4 26
```

**דוגמה 2: קלט**

```text
5
5
```

**פלט:**

```text
25 0 25
```

---

## 15. הנחה לפי כמות: מחסן

**קוד הפתרון:**

```python
price = int(input())
qty = int(input())
gross = price * qty
discount = 0
if qty >= 12:
    discount = 8
if discount > gross:
    discount = gross
print(gross, discount, gross - discount)
```

**דוגמה 1: קלט**

```text
5
12
```

**פלט:**

```text
60 8 52
```

**דוגמה 2: קלט**

```text
5
11
```

**פלט:**

```text
55 0 55
```

---

## 16. הנחה לפי כמות: חניון

**קוד הפתרון:**

```python
price = int(input())
qty = int(input())
gross = price * qty
discount = 0
if qty >= 8:
    discount = 6
if discount > gross:
    discount = gross
print(gross, discount, gross - discount)
```

**דוגמה 1: קלט**

```text
5
8
```

**פלט:**

```text
40 6 34
```

**דוגמה 2: קלט**

```text
5
7
```

**פלט:**

```text
35 0 35
```

---

## 17. בחירה בין ספקים: חנות

**קוד הפתרון:**

```python
pa = int(input())
ta = int(input())
pb = int(input())
tb = int(input())
if ta > 20 and tb > 20:
    print("NONE")
elif ta <= 20 and (tb > 20 or pa <= pb):
    print("A", pa)
else:
    print("B", pb)
```

**דוגמה 1: קלט**

```text
8
20
6
21
```

**פלט:**

```text
A 8
```

**דוגמה 2: קלט**

```text
8
20
8
20
```

**פלט:**

```text
A 8
```

**דוגמה 3: קלט**

```text
8
21
5
22
```

**פלט:**

```text
NONE
```

---

## 18. בחירה בין ספקים: מעבדה

**קוד הפתרון:**

```python
pa = int(input())
ta = int(input())
pb = int(input())
tb = int(input())
if ta > 15 and tb > 15:
    print("NONE")
elif ta <= 15 and (tb > 15 or pa <= pb):
    print("A", pa)
else:
    print("B", pb)
```

**דוגמה 1: קלט**

```text
8
15
6
16
```

**פלט:**

```text
A 8
```

**דוגמה 2: קלט**

```text
8
15
8
15
```

**פלט:**

```text
A 8
```

**דוגמה 3: קלט**

```text
8
16
5
17
```

**פלט:**

```text
NONE
```

---

## 19. בחירה בין ספקים: מחסן

**קוד הפתרון:**

```python
pa = int(input())
ta = int(input())
pb = int(input())
tb = int(input())
if ta > 30 and tb > 30:
    print("NONE")
elif ta <= 30 and (tb > 30 or pa <= pb):
    print("A", pa)
else:
    print("B", pb)
```

**דוגמה 1: קלט**

```text
8
30
6
31
```

**פלט:**

```text
A 8
```

**דוגמה 2: קלט**

```text
8
30
8
30
```

**פלט:**

```text
A 8
```

**דוגמה 3: קלט**

```text
8
31
5
32
```

**פלט:**

```text
NONE
```

---

## 20. בחירה בין ספקים: חניון

**קוד הפתרון:**

```python
pa = int(input())
ta = int(input())
pb = int(input())
tb = int(input())
if ta > 18 and tb > 18:
    print("NONE")
elif ta <= 18 and (tb > 18 or pa <= pb):
    print("A", pa)
else:
    print("B", pb)
```

**דוגמה 1: קלט**

```text
8
18
6
19
```

**פלט:**

```text
A 8
```

**דוגמה 2: קלט**

```text
8
18
8
18
```

**פלט:**

```text
A 8
```

**דוגמה 3: קלט**

```text
8
19
5
20
```

**פלט:**

```text
NONE
```

---

## 21. מכירת יחידות: חנות

**קוד הפתרון:**

```python
stock = int(input())
qty = int(input())
paid = int(input())
refund = paid
if qty <= 0:
    status = "INVALID"
elif qty > stock:
    status = "STOCK"
elif paid < qty * 3:
    status = "FUNDS"
else:
    status = "OK"
    stock -= qty
    refund = paid - qty * 3
print(status, stock, refund)
```

**דוגמה 1: קלט**

```text
10
10
30
```

**פלט:**

```text
OK 0 0
```

**דוגמה 2: קלט**

```text
10
10
29
```

**פלט:**

```text
FUNDS 10 29
```

**דוגמה 3: קלט**

```text
10
11
33
```

**פלט:**

```text
STOCK 10 33
```

---

## 22. מכירת יחידות: מעבדה

**קוד הפתרון:**

```python
stock = int(input())
qty = int(input())
paid = int(input())
refund = paid
if qty <= 0:
    status = "INVALID"
elif qty > stock:
    status = "STOCK"
elif paid < qty * 2:
    status = "FUNDS"
else:
    status = "OK"
    stock -= qty
    refund = paid - qty * 2
print(status, stock, refund)
```

**דוגמה 1: קלט**

```text
6
6
12
```

**פלט:**

```text
OK 0 0
```

**דוגמה 2: קלט**

```text
6
6
11
```

**פלט:**

```text
FUNDS 6 11
```

**דוגמה 3: קלט**

```text
6
7
14
```

**פלט:**

```text
STOCK 6 14
```

---

## 23. מכירת יחידות: מחסן

**קוד הפתרון:**

```python
stock = int(input())
qty = int(input())
paid = int(input())
refund = paid
if qty <= 0:
    status = "INVALID"
elif qty > stock:
    status = "STOCK"
elif paid < qty * 4:
    status = "FUNDS"
else:
    status = "OK"
    stock -= qty
    refund = paid - qty * 4
print(status, stock, refund)
```

**דוגמה 1: קלט**

```text
12
12
48
```

**פלט:**

```text
OK 0 0
```

**דוגמה 2: קלט**

```text
12
12
47
```

**פלט:**

```text
FUNDS 12 47
```

**דוגמה 3: קלט**

```text
12
13
52
```

**פלט:**

```text
STOCK 12 52
```

---

## 24. מכירת יחידות: חניון

**קוד הפתרון:**

```python
stock = int(input())
qty = int(input())
paid = int(input())
refund = paid
if qty <= 0:
    status = "INVALID"
elif qty > stock:
    status = "STOCK"
elif paid < qty * 5:
    status = "FUNDS"
else:
    status = "OK"
    stock -= qty
    refund = paid - qty * 5
print(status, stock, refund)
```

**דוגמה 1: קלט**

```text
8
8
40
```

**פלט:**

```text
OK 0 0
```

**דוגמה 2: קלט**

```text
8
8
39
```

**פלט:**

```text
FUNDS 8 39
```

**דוגמה 3: קלט**

```text
8
9
45
```

**פלט:**

```text
STOCK 8 45
```

---

## 25. מדידת חריגה: חנות

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
if a < 0 or a > 20 or b < 0 or b > 10:
    print("INVALID")
else:
    score = a + 5 * b
    if score > 30:
        print("ALERT", score)
    else:
        print("NORMAL", score)
```

**דוגמה 1: קלט**

```text
20
10
```

**פלט:**

```text
ALERT 70
```

**דוגמה 2: קלט**

```text
21
0
```

**פלט:**

```text
INVALID
```

**דוגמה 3: קלט**

```text
0
0
```

**פלט:**

```text
NORMAL 0
```

---

## 26. מדידת חריגה: מעבדה

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
if a < 0 or a > 15 or b < 0 or b > 6:
    print("INVALID")
else:
    score = a + 4 * b
    if score > 21:
        print("ALERT", score)
    else:
        print("NORMAL", score)
```

**דוגמה 1: קלט**

```text
15
6
```

**פלט:**

```text
ALERT 39
```

**דוגמה 2: קלט**

```text
16
0
```

**פלט:**

```text
INVALID
```

**דוגמה 3: קלט**

```text
0
0
```

**פלט:**

```text
NORMAL 0
```

---

## 27. מדידת חריגה: מחסן

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
if a < 0 or a > 30 or b < 0 or b > 12:
    print("INVALID")
else:
    score = a + 8 * b
    if score > 42:
        print("ALERT", score)
    else:
        print("NORMAL", score)
```

**דוגמה 1: קלט**

```text
30
12
```

**פלט:**

```text
ALERT 126
```

**דוגמה 2: קלט**

```text
31
0
```

**פלט:**

```text
INVALID
```

**דוגמה 3: קלט**

```text
0
0
```

**פלט:**

```text
NORMAL 0
```

---

## 28. מדידת חריגה: חניון

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
if a < 0 or a > 18 or b < 0 or b > 8:
    print("INVALID")
else:
    score = a + 6 * b
    if score > 26:
        print("ALERT", score)
    else:
        print("NORMAL", score)
```

**דוגמה 1: קלט**

```text
18
8
```

**פלט:**

```text
ALERT 66
```

**דוגמה 2: קלט**

```text
19
0
```

**פלט:**

```text
INVALID
```

**דוגמה 3: קלט**

```text
0
0
```

**פלט:**

```text
NORMAL 0
```

---

## 29. דירוג שלוש מועמדות: חנות

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
best = a
name = "A"
if b > best:
    best = b
    name = "B"
if c > best:
    best = c
    name = "C"
if best >= 10:
    print(name, best)
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
10
20
20
```

**פלט:**

```text
B 20
```

**דוגמה 2: קלט**

```text
9
0
0
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
10
10
20
```

**פלט:**

```text
C 20
```

---

## 30. דירוג שלוש מועמדות: מעבדה

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
best = a
name = "A"
if b > best:
    best = b
    name = "B"
if c > best:
    best = c
    name = "C"
if best >= 6:
    print(name, best)
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
6
15
15
```

**פלט:**

```text
B 15
```

**דוגמה 2: קלט**

```text
5
0
0
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
6
6
15
```

**פלט:**

```text
C 15
```

---

## 31. דירוג שלוש מועמדות: מחסן

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
best = a
name = "A"
if b > best:
    best = b
    name = "B"
if c > best:
    best = c
    name = "C"
if best >= 12:
    print(name, best)
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
12
30
30
```

**פלט:**

```text
B 30
```

**דוגמה 2: קלט**

```text
11
0
0
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
12
12
30
```

**פלט:**

```text
C 30
```

---

## 32. דירוג שלוש מועמדות: חניון

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
best = a
name = "A"
if b > best:
    best = b
    name = "B"
if c > best:
    best = c
    name = "C"
if best >= 8:
    print(name, best)
else:
    print("NONE")
```

**דוגמה 1: קלט**

```text
8
18
18
```

**פלט:**

```text
B 18
```

**דוגמה 2: קלט**

```text
7
0
0
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
8
8
18
```

**פלט:**

```text
C 18
```

---

## 33. עלות מדורגת: חנות

**קוד הפתרון:**

```python
qty = int(input())
if qty <= 10:
    cost = qty * 3
elif qty <= 20:
    cost = 10 * 3 + (qty - 10) * 5
else:
    cost = 10 * 3 + 10 * 5 + (qty - 20) * 8
print("Cost:", cost)
print("Units:", qty)
```

**דוגמה 1: קלט**

```text
10
```

**פלט:**

```text
Cost: 30
Units: 10
```

**דוגמה 2: קלט**

```text
20
```

**פלט:**

```text
Cost: 80
Units: 20
```

**דוגמה 3: קלט**

```text
23
```

**פלט:**

```text
Cost: 104
Units: 23
```

---

## 34. עלות מדורגת: מעבדה

**קוד הפתרון:**

```python
qty = int(input())
if qty <= 6:
    cost = qty * 2
elif qty <= 15:
    cost = 6 * 2 + (qty - 6) * 4
else:
    cost = 6 * 2 + 9 * 4 + (qty - 15) * 6
print("Cost:", cost)
print("Units:", qty)
```

**דוגמה 1: קלט**

```text
6
```

**פלט:**

```text
Cost: 12
Units: 6
```

**דוגמה 2: קלט**

```text
15
```

**פלט:**

```text
Cost: 48
Units: 15
```

**דוגמה 3: קלט**

```text
18
```

**פלט:**

```text
Cost: 66
Units: 18
```

---

## 35. עלות מדורגת: מחסן

**קוד הפתרון:**

```python
qty = int(input())
if qty <= 12:
    cost = qty * 4
elif qty <= 30:
    cost = 12 * 4 + (qty - 12) * 8
else:
    cost = 12 * 4 + 18 * 8 + (qty - 30) * 12
print("Cost:", cost)
print("Units:", qty)
```

**דוגמה 1: קלט**

```text
12
```

**פלט:**

```text
Cost: 48
Units: 12
```

**דוגמה 2: קלט**

```text
30
```

**פלט:**

```text
Cost: 192
Units: 30
```

**דוגמה 3: קלט**

```text
33
```

**פלט:**

```text
Cost: 228
Units: 33
```

---

## 36. עלות מדורגת: חניון

**קוד הפתרון:**

```python
qty = int(input())
if qty <= 8:
    cost = qty * 5
elif qty <= 18:
    cost = 8 * 5 + (qty - 8) * 6
else:
    cost = 8 * 5 + 10 * 6 + (qty - 18) * 11
print("Cost:", cost)
print("Units:", qty)
```

**דוגמה 1: קלט**

```text
8
```

**פלט:**

```text
Cost: 40
Units: 8
```

**דוגמה 2: קלט**

```text
18
```

**פלט:**

```text
Cost: 100
Units: 18
```

**דוגמה 3: קלט**

```text
21
```

**פלט:**

```text
Cost: 133
Units: 21
```

---

## 37. בחירת תוכנית: חנות

**קוד הפתרון:**

```python
budget = int(input())
time = int(input())
price_a = int(input())
price_b = int(input())
value = 0
name = "NONE"
if price_b <= budget and 20 <= time:
    name = "B"
    budget -= price_b
    time -= 20
    value = 8
elif price_a <= budget and 10 <= time:
    name = "A"
    budget -= price_a
    time -= 10
    value = 5
print(name, budget, time, value)
```

**דוגמה 1: קלט**

```text
20
20
10
20
```

**פלט:**

```text
B 0 0 8
```

**דוגמה 2: קלט**

```text
20
19
10
20
```

**פלט:**

```text
A 10 9 5
```

**דוגמה 3: קלט**

```text
9
10
10
20
```

**פלט:**

```text
NONE 9 10 0
```

---

## 38. בחירת תוכנית: מעבדה

**קוד הפתרון:**

```python
budget = int(input())
time = int(input())
price_a = int(input())
price_b = int(input())
value = 0
name = "NONE"
if price_b <= budget and 15 <= time:
    name = "B"
    budget -= price_b
    time -= 15
    value = 6
elif price_a <= budget and 6 <= time:
    name = "A"
    budget -= price_a
    time -= 6
    value = 4
print(name, budget, time, value)
```

**דוגמה 1: קלט**

```text
20
15
10
20
```

**פלט:**

```text
B 0 0 6
```

**דוגמה 2: קלט**

```text
20
14
10
20
```

**פלט:**

```text
A 10 8 4
```

**דוגמה 3: קלט**

```text
9
6
10
20
```

**פלט:**

```text
NONE 9 6 0
```

---

## 39. בחירת תוכנית: מחסן

**קוד הפתרון:**

```python
budget = int(input())
time = int(input())
price_a = int(input())
price_b = int(input())
value = 0
name = "NONE"
if price_b <= budget and 30 <= time:
    name = "B"
    budget -= price_b
    time -= 30
    value = 12
elif price_a <= budget and 12 <= time:
    name = "A"
    budget -= price_a
    time -= 12
    value = 8
print(name, budget, time, value)
```

**דוגמה 1: קלט**

```text
20
30
10
20
```

**פלט:**

```text
B 0 0 12
```

**דוגמה 2: קלט**

```text
20
29
10
20
```

**פלט:**

```text
A 10 17 8
```

**דוגמה 3: קלט**

```text
9
12
10
20
```

**פלט:**

```text
NONE 9 12 0
```

---

## 40. בחירת תוכנית: חניון

**קוד הפתרון:**

```python
budget = int(input())
time = int(input())
price_a = int(input())
price_b = int(input())
value = 0
name = "NONE"
if price_b <= budget and 18 <= time:
    name = "B"
    budget -= price_b
    time -= 18
    value = 11
elif price_a <= budget and 8 <= time:
    name = "A"
    budget -= price_a
    time -= 8
    value = 6
print(name, budget, time, value)
```

**דוגמה 1: קלט**

```text
20
18
10
20
```

**פלט:**

```text
B 0 0 11
```

**דוגמה 2: קלט**

```text
20
17
10
20
```

**פלט:**

```text
A 10 9 6
```

**דוגמה 3: קלט**

```text
9
8
10
20
```

**פלט:**

```text
NONE 9 8 0
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../README.md)
