# פתרונות לדוגמה | פעולות חשבון

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. שלוש פעולות חשבון: קופה

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
```

**דוגמה 1: קלט**

```text
12
7
```

**פלט:**

```text
Sum: 19
Difference: 5
Product: 84
```

**דוגמה 2: קלט**

```text
-2
5
```

**פלט:**

```text
Sum: 3
Difference: -7
Product: -10
```

---

## 02. מאזן הכנסות והוצאות

**קוד הפתרון:**

```python
income = int(input())
expense = int(input())
left = income - expense
print(left, expense * 2)
print(left + expense)
```

**דוגמה 1: קלט**

```text
19
4
```

**פלט:**

```text
15 8
19
```

**דוגמה 2: קלט**

```text
5
8
```

**פלט:**

```text
-3 16
5
```

---

## 03. ממוצע שלם

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
total = a + b + c
print(total)
print(total // 3, total % 3)
```

**דוגמה 1: קלט**

```text
25
6
2
```

**פלט:**

```text
33
11 0
```

**דוגמה 2: קלט**

```text
3
3
3
```

**פלט:**

```text
9
3 0
```

---

## 04. סדר פעולות

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
x = (a + b) * c
y = a + b * c
print(x, y)
print(x - y)
```

**דוגמה 1: קלט**

```text
34
9
4
```

**פלט:**

```text
172 70
102
```

**דוגמה 2: קלט**

```text
3
2
1
```

**פלט:**

```text
5 5
0
```

---

## 05. חלוקה לארגזים: קופה

**קוד הפתרון:**

```python
units = int(input())
capacity = int(input())
print("Full:", units // capacity)
print("Left:", units % capacity)
```

**דוגמה 1: קלט**

```text
87
7
```

**פלט:**

```text
Full: 12
Left: 3
```

**דוגמה 2: קלט**

```text
84
7
```

**פלט:**

```text
Full: 12
Left: 0
```

---

## 06. חלוקת מדבקות

**קוד הפתרון:**

```python
stickers = int(input())
students = int(input())
each = stickers // students
print(each, stickers % students)
print(each * students)
```

**דוגמה 1: קלט**

```text
81
4
```

**פלט:**

```text
20 1
80
```

**דוגמה 2: קלט**

```text
3
8
```

**פלט:**

```text
0 3
0
```

---

## 07. הרכב שטרות ומטבעות

**קוד הפתרון:**

```python
amount = int(input())
notes = amount // 20
rest = amount % 20
coins = rest // 5
print(notes, coins, rest % 5)
```

**דוגמה 1: קלט**

```text
97
```

**פלט:**

```text
4 3 2
```

**דוגמה 2: קלט**

```text
40
```

**פלט:**

```text
2 0 0
```

---

## 08. שני שלבי אריזה

**קוד הפתרון:**

```python
items = int(input())
trays = items // 6
print(trays // 4, trays % 4, items % 6)
```

**דוגמה 1: קלט**

```text
90
```

**פלט:**

```text
3 3 0
```

**דוגמה 2: קלט**

```text
24
```

**פלט:**

```text
1 0 0
```

---

## 09. עלות הזמנה: קופה

**קוד הפתרון:**

```python
price = int(input())
qty = int(input())
fee = int(input())
subtotal = price * qty
print("Subtotal:", subtotal)
print("Total:", subtotal + fee)
```

**דוגמה 1: קלט**

```text
12
7
3
```

**פלט:**

```text
Subtotal: 84
Total: 87
```

**דוגמה 2: קלט**

```text
10
0
5
```

**פלט:**

```text
Subtotal: 0
Total: 5
```

---

## 10. שתי שורות בקופה

**קוד הפתרון:**

```python
p1 = int(input())
q1 = int(input())
p2 = int(input())
q2 = int(input())
a = p1 * q1
b = p2 * q2
print(a, b)
print(a + b)
```

**דוגמה 1: קלט**

```text
19
4
5
2
```

**פלט:**

```text
76 10
86
```

**דוגמה 2: קלט**

```text
10
0
7
1
```

**פלט:**

```text
0 7
7
```

---

## 11. הנחה לכל יחידה

**קוד הפתרון:**

```python
price = int(input())
qty = int(input())
discount = int(input())
gross = price * qty
off = discount * qty
print(gross, off, gross - off)
```

**דוגמה 1: קלט**

```text
25
6
2
```

**פלט:**

```text
150 12 138
```

**דוגמה 2: קלט**

```text
10
0
3
```

**פלט:**

```text
0 0 0
```

---

## 12. השוואת דמי משלוח

**קוד הפתרון:**

```python
price = int(input())
qty = int(input())
fee_a = int(input())
fee_b = int(input())
subtotal = price * qty
a = subtotal + fee_a
b = subtotal + fee_b
print(subtotal)
print(a, b, a - b)
```

**דוגמה 1: קלט**

```text
34
2
9
4
```

**פלט:**

```text
68
77 72 5
```

**דוגמה 2: קלט**

```text
5
3
2
2
```

**פלט:**

```text
15
17 17 0
```

---

## 13. זמן בדקות: קופה

**קוד הפתרון:**

```python
minutes = int(input())
hours = minutes // 60
left = minutes % 60
print(hours, left)
print("Check:", hours * 60 + left)
```

**דוגמה 1: קלט**

```text
727
```

**פלט:**

```text
12 7
Check: 727
```

**דוגמה 2: קלט**

```text
60
```

**פלט:**

```text
1 0
Check: 60
```

---

## 14. ימים ושעות

**קוד הפתרון:**

```python
hours = int(input())
print(hours // 24, hours % 24)
print(hours * 60)
```

**דוגמה 1: קלט**

```text
49
```

**פלט:**

```text
2 1
2940
```

**דוגמה 2: קלט**

```text
24
```

**פלט:**

```text
1 0
1440
```

---

## 15. המרה משניות

**קוד הפתרון:**

```python
seconds = int(input())
print(seconds // 60, seconds % 60)
print(seconds // 15)
```

**דוגמה 1: קלט**

```text
125
```

**פלט:**

```text
2 5
8
```

**דוגמה 2: קלט**

```text
60
```

**פלט:**

```text
1 0
4
```

---

## 16. שעון משמרת

**קוד הפתרון:**

```python
start = int(input())
duration = int(input())
end_hour = start + duration
print(end_hour % 24, end_hour // 24)
```

**דוגמה 1: קלט**

```text
22
5
```

**פלט:**

```text
3 1
```

**דוגמה 2: קלט**

```text
0
48
```

**פלט:**

```text
0 2
```

---

## 17. שטח והיקף: קופה

**קוד הפתרון:**

```python
length = int(input())
width = int(input())
print("Area:", length * width)
print("Perimeter:", 2 * (length + width))
print("Square:", length ** 2)
```

**דוגמה 1: קלט**

```text
12
7
```

**פלט:**

```text
Area: 84
Perimeter: 38
Square: 144
```

**דוגמה 2: קלט**

```text
5
5
```

**פלט:**

```text
Area: 25
Perimeter: 20
Square: 25
```

---

## 18. שטח מסגרת

**קוד הפתרון:**

```python
length = int(input())
width = int(input())
border = int(input())
inside = length * width
outside = (length + border * 2) * (width + border * 2)
print(inside, outside, outside - inside)
```

**דוגמה 1: קלט**

```text
19
4
2
```

**פלט:**

```text
76 184 108
```

**דוגמה 2: קלט**

```text
5
5
0
```

**פלט:**

```text
25 25 0
```

---

## 19. נפח ושטח פנים

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
print(a * b * c)
print(2 * (a * b + a * c + b * c))
```

**דוגמה 1: קלט**

```text
25
6
2
```

**פלט:**

```text
300
424
```

**דוגמה 2: קלט**

```text
1
1
1
```

**פלט:**

```text
1
6
```

---

## 20. הגדלת ריבוע

**קוד הפתרון:**

```python
side = int(input())
extra = int(input())
old_area = side ** 2
next_area = (side + extra) ** 2
print(old_area, next_area, next_area - old_area)
```

**דוגמה 1: קלט**

```text
34
4
```

**פלט:**

```text
1156 1444 288
```

**דוגמה 2: קלט**

```text
5
0
```

**פלט:**

```text
25 25 0
```

---

## 21. פירוק מספר: קופה

**קוד הפתרון:**

```python
number = int(input())
hundreds = number // 100
rest = number % 100
tens = rest // 10
ones = rest % 10
print(hundreds, tens, ones)
print("Sum:", hundreds + tens + ones)
```

**דוגמה 1: קלט**

```text
256
```

**פלט:**

```text
2 5 6
Sum: 13
```

**דוגמה 2: קלט**

```text
909
```

**פלט:**

```text
9 0 9
Sum: 18
```

---

## 22. מספר בן ארבע ספרות

**קוד הפתרון:**

```python
n = int(input())
a = n // 1000
rest = n % 1000
b = rest // 100
rest = rest % 100
c = rest // 10
d = rest % 10
print(a, b, c, d)
print(a + b + c + d, a + d)
```

**דוגמה 1: קלט**

```text
1974
```

**פלט:**

```text
1 9 7 4
21 5
```

**דוגמה 2: קלט**

```text
9009
```

**פלט:**

```text
9 0 0 9
18 18
```

---

## 23. היפוך ספרות

**קוד הפתרון:**

```python
n = int(input())
a = n // 100
rest = n % 100
b = rest // 10
c = rest % 10
reverse = c * 100 + b * 10 + a
print(reverse, n - reverse)
```

**דוגמה 1: קלט**

```text
625
```

**פלט:**

```text
526 99
```

**דוגמה 2: קלט**

```text
120
```

**פלט:**

```text
21 99
```

---

## 24. החלפת ספרות חיצוניות

**קוד הפתרון:**

```python
n = int(input())
first = n // 1000
rest = n % 1000
middle = rest // 10
last = n % 10
result = last * 1000 + middle * 10 + first
print(result, first + last)
```

**דוגמה 1: קלט**

```text
3497
```

**פלט:**

```text
7493 10
```

**דוגמה 2: קלט**

```text
1000
```

**פלט:**

```text
1 1
```

---

## 25. עיגול חבילות: קופה

**קוד הפתרון:**

```python
items = int(input())
capacity = int(input())
rounded = items + capacity - 1
packs = rounded // capacity
print("Packs:", packs)
print("Empty:", packs * capacity - items)
```

**דוגמה 1: קלט**

```text
87
7
```

**פלט:**

```text
Packs: 13
Empty: 4
```

**דוגמה 2: קלט**

```text
84
7
```

**פלט:**

```text
Packs: 12
Empty: 0
```

---

## 26. הקצאת שולחנות

**קוד הפתרון:**

```python
guests = int(input())
cap = int(input())
rounded = guests + cap - 1
tables = rounded // cap
print(tables, guests // cap, tables * cap - guests)
```

**דוגמה 1: קלט**

```text
81
4
```

**פלט:**

```text
21 20 3
```

**דוגמה 2: קלט**

```text
0
6
```

**פלט:**

```text
0 0 0
```

---

## 27. תכנון אוטובוסים קטנים

**קוד הפתרון:**

```python
people = int(input())
big = int(input())
small_cap = int(input())
left = people - big * 40
rounded = left + small_cap - 1
small = rounded // small_cap
print(left, small, small * small_cap - left)
```

**דוגמה 1: קלט**

```text
125
2
12
```

**פלט:**

```text
45 4 3
```

**דוגמה 2: קלט**

```text
80
2
10
```

**פלט:**

```text
0 0 0
```

---

## 28. דפים וחבילות

**קוד הפתרון:**

```python
pages = int(input())
cap = int(input())
rounded = pages + 1
sheets = rounded // 2
rounded = sheets + cap - 1
packs = rounded // cap
print(sheets, packs, packs * cap - sheets)
```

**דוגמה 1: קלט**

```text
69
10
```

**פלט:**

```text
35 4 5
```

**דוגמה 2: קלט**

```text
20
5
```

**פלט:**

```text
10 2 0
```

---

## 29. תקציב וחיסכון: קופה

**קוד הפתרון:**

```python
budget = int(input())
price = int(input())
qty = int(input())
spent = price * qty
left = budget - spent
print("Spent:", spent)
print("Left:", left)
print("Extra:", left // price)
```

**דוגמה 1: קלט**

```text
99
12
7
```

**פלט:**

```text
Spent: 84
Left: 15
Extra: 1
```

**דוגמה 2: קלט**

```text
40
10
4
```

**פלט:**

```text
Spent: 40
Left: 0
Extra: 0
```

---

## 30. יכולת רכישה

**קוד הפתרון:**

```python
budget = int(input())
price = int(input())
qty = int(input())
left = budget - price * qty
maximum = budget // price
print(left, maximum, maximum - qty)
```

**דוגמה 1: קלט**

```text
100
19
4
```

**פלט:**

```text
24 5 1
```

**דוגמה 2: קלט**

```text
40
10
4
```

**פלט:**

```text
0 4 0
```

---

## 31. חיסכון ליעד

**קוד הפתרון:**

```python
initial = int(input())
monthly = int(input())
months = int(input())
target = int(input())
total = initial + monthly * months
left = target - total
rounded = left + monthly - 1
print(total, left, rounded // monthly)
```

**דוגמה 1: קלט**

```text
25
6
2
50
```

**פלט:**

```text
37 13 3
```

**דוגמה 2: קלט**

```text
0
5
2
10
```

**פלט:**

```text
10 0 0
```

---

## 32. תקציב לשלוש הוצאות

**קוד הפתרון:**

```python
budget = int(input())
a = int(input())
b = int(input())
c = int(input())
spent = a + b + c
left = budget - spent
print(spent, left)
print(left // 4, left % 4)
```

**דוגמה 1: קלט**

```text
100
34
9
4
```

**פלט:**

```text
47 53
13 1
```

**דוגמה 2: קלט**

```text
10
2
3
5
```

**פלט:**

```text
10 0
0 0
```

---

## 33. שלושה ציונים משוקללים: קופה

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
weighted = 2 * a + 3 * b + 5 * c
print(weighted)
print(weighted // 10, weighted % 10)
```

**דוגמה 1: קלט**

```text
72
77
83
```

**פלט:**

```text
790
79 0
```

**דוגמה 2: קלט**

```text
100
100
100
```

**פלט:**

```text
1000
100 0
```

---

## 34. ציון בשני משקלים

**קוד הפתרון:**

```python
exam = int(input())
work = int(input())
weighted = exam * 7 + work * 3
print(weighted)
print(weighted // 10, weighted % 10)
```

**דוגמה 1: קלט**

```text
89
74
```

**פלט:**

```text
845
84 5
```

**דוגמה 2: קלט**

```text
100
100
```

**פלט:**

```text
1000
100 0
```

---

## 35. ארבעה ציונים

**קוד הפתרון:**

```python
a = int(input())
b = int(input())
c = int(input())
d = int(input())
weighted = a + 2 * b + 3 * c + 4 * d
print(a + b + c + d)
print(weighted // 10, weighted % 10)
```

**דוגמה 1: קלט**

```text
85
76
92
70
```

**פלט:**

```text
323
79 3
```

**דוגמה 2: קלט**

```text
100
100
100
100
```

**פלט:**

```text
400
100 0
```

---

## 36. אחוז הצלחה

**קוד הפתרון:**

```python
success = int(input())
tries = int(input())
numerator = success * 100
print(numerator // tries, numerator % tries)
print(tries - success)
```

**דוגמה 1: קלט**

```text
9
14
```

**פלט:**

```text
64 4
5
```

**דוגמה 2: קלט**

```text
0
5
```

**פלט:**

```text
0 0
5
```

---

## 37. מעקב מלאי רב-שלבי: קופה

**קוד הפתרון:**

```python
initial = int(input())
received = int(input())
sold = int(input())
capacity = int(input())
stock = initial + received
print("Received:", stock)
stock -= sold
print("Stock:", stock)
print(stock // capacity, stock % capacity)
print("Check:", stock + sold - received)
```

**דוגמה 1: קלט**

```text
84
12
21
7
```

**פלט:**

```text
Received: 96
Stock: 75
10 5
Check: 84
```

**דוגמה 2: קלט**

```text
10
5
15
4
```

**פלט:**

```text
Received: 15
Stock: 0
0 0
Check: 10
```

---

## 38. מאזן מחסן

**קוד הפתרון:**

```python
initial = int(input())
a = int(input())
b = int(input())
c = int(input())
d = int(input())
incoming = a + b
outgoing = c + d
stock = initial + incoming
print(incoming, outgoing, stock)
stock -= outgoing
print(stock, stock + outgoing - incoming)
```

**דוגמה 1: קלט**

```text
19
4
5
3
2
```

**פלט:**

```text
9 5 28
23 19
```

**דוגמה 2: קלט**

```text
10
0
0
3
7
```

**פלט:**

```text
0 10 10
0 10
```

---

## 39. ייצור ואריזה

**קוד הפתרון:**

```python
material = int(input())
per_item = int(input())
capacity = int(input())
made = material // per_item
print(made, material % per_item)
print(made // capacity, made % capacity)
```

**דוגמה 1: קלט**

```text
150
6
7
```

**פלט:**

```text
25 0
3 4
```

**דוגמה 2: קלט**

```text
10
3
2
```

**פלט:**

```text
3 1
1 1
```

---

## 40. תכנון נסיעות

**קוד הפתרון:**

```python
distance = int(input())
trips = int(input())
rate = int(input())
fuel = int(input())
round_trip = distance * 2
used = round_trip * trips * rate
left = fuel - used
per_trip = round_trip * rate
print(round_trip * trips, used, left)
print(left // per_trip)
```

**דוגמה 1: קלט**

```text
34
2
1
200
```

**פלט:**

```text
136 136 64
0
```

**דוגמה 2: קלט**

```text
10
0
2
40
```

**פלט:**

```text
0 0 40
1
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../README.md)
