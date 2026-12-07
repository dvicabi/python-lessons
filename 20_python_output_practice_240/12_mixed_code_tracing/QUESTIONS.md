<div dir="rtl">

# קריאת קוד: 18 תרגילי חיזוי פלט

[חזרה לתוכן העניינים](README.md)

## הנחיות

אין להריץ את הקוד לפני הפתרון.

כתבו את כל הפלט, בדיוק לפי סדר ההדפסות.

בכל שאלה שבה נדרשת טבלת מעקב, צרו אותה בעצמכם ורשמו את הערכים לפני ואחרי שינויים רלוונטיים.

בחרו רק תרגילים בנושאים שכבר למדתם.

---

## תרגיל 01 | יסודות

סדר הדפסות

מה הפלט המדויק שיודפס?

שימו לב למפרידים ולמעבר בין שורות.

<div dir="ltr">

```python
print("A", "B", sep="::", end="|")
print(2 + 3, "C", sep="-", end="!")
print("x" * 3)
print("7" + "2", 7 + 2, sep="/")
```

</div>

---

## תרגיל 02 | יסודות

שינוי משתנים וסדר חישוב

מה הפלט המדויק שיודפס?

הכינו טבלת מעקב למשתנים a, b, c, text.

<div dir="ltr">

```python
a = 19
b = 4
c = a // b
text = str(a % b) + str(c)
a = b + c
b = a - b * 2
c = a % (b + 3)
print(text, a, b, c)
print(str(c) * 2 + str(a - b))
```

</div>

---

## תרגיל 03 | תנאים

תנאים עצמאיים

מה הפלט המדויק שיודפס?

עקבו אחרי a, b, c לאחר כל תנאי.

<div dir="ltr">

```python
a = 8
b = 5
c = 2
if (a + b) % 2 == 1:
    a -= c
    if a > b:
        b += 2
    else:
        c += 3
else:
    b -= 1
if a < b:
    c += b - a
elif a == b:
    a += c
else:
    b = c
if (a + c) % 3 == 0:
    a += b
else:
    c -= 1
print(a, b, c)
```

</div>

---

## תרגיל 04 | תנאים

סדר בדיקות

מה הפלט המדויק שיודפס?

רשמו איזה ענף מתבצע בכל בדיקה ועקבו אחרי x, y, z.

<div dir="ltr">

```python
x = 12
y = 7
z = 3
if x // y == 1 and y % z == 1:
    y = x - y
    if y > z:
        z = y - z
    else:
        x += z
else:
    x -= 2
if x % (z + 1) == 0 or y == z:
    y += x // (z + 1)
    if y > x:
        x = y - z
else:
    z += y
if x > y:
    print("A", x - y)
else:
    print("B", y - x)
print(x, y, z)
```

</div>

---

## תרגיל 05 | לולאות

קצב משתנה בלולאת while

מה הפלט המדויק שיודפס?

עקבו אחרי i, a, b, total בכל איטרציה.

<div dir="ltr">

```python
i = 1
a = 3
b = 8
total = 0
while i <= 9:
    if (a + i) % 3 == 0:
        b -= i
        if b < a:
            a += 2
    else:
        a += i % 4
    if b % 2 == 0:
        total += a - b
        i += 2
    else:
        total += b + 1
        i += 1
    print(i, a, b, total)
print("FINAL", i, a, b, total)
```

</div>

---

## תרגיל 06 | לולאות

עיבוד ספרות ושינוי מצב

מה הפלט המדויק שיודפס?

עקבו אחרי n, d, left, right, turns בכל איטרציה.

<div dir="ltr">

```python
n = 50736
left = 1
right = 4
turns = 0
while n > 0:
    d = n % 10
    if d >= right:
        left += d - right
        if left % 2 == 0:
            turns += 1
    else:
        right -= d
    if left > right:
        right += left % 3
    elif d == 0:
        left += 2
    else:
        left -= 1
    n //= 10
    print(d, left, right, turns)
print("FINAL", n, left, right, turns)
```

</div>

---

## תרגיל 07 | לולאות

סריקה לאחור עם תנאים

מה הפלט המדויק שיודפס?

עקבו אחרי i, credit, cost, count.

שימו לב לערכים אחרי כל תנאי.

<div dir="ltr">

```python
credit = 9
cost = 2
count = 0
for i in range(9, 0, -2):
    if i + cost > credit:
        cost += i % 4
        if cost % 2 == 0:
            credit += 3
    else:
        credit -= i
        count += 1
    if credit - cost >= 4:
        cost += 2
    else:
        credit += i // 2
    if (credit + cost) % 5 == 0:
        count += 2
    print(i, credit, cost, count)
print("FINAL", credit, cost, count)
```

</div>

---

## תרגיל 08 | לולאות

ערך קודם מול ערך נוכחי

מה הפלט המדויק שיודפס?

עקבו אחרי i, prev, current, hits, balance בכל סיבוב.

<div dir="ltr">

```python
prev = 2
current = 5
hits = 0
balance = 1
for i in range(1, 7):
    old = current
    if (prev + i) % 2 == 0:
        current += i
        if current > balance + 4:
            hits += 1
    else:
        current -= prev % 3
    if current > old:
        balance += current - old
    elif current == old:
        hits -= 1
    else:
        balance -= 2
    prev = old
    print(i, prev, current, hits, balance)
print("FINAL", prev, current, hits, balance)
```

</div>

---

## תרגיל 09 | לולאות מקוננות

גבול פנימי משתנה

מה הפלט המדויק שיודפס?

עקבו אחרי i, j, limit, score, count בכל איטרציה פנימית.

<div dir="ltr">

```python
limit = 2
score = 4
count = 0
for i in range(1, 4):
    j = 1
    while j <= limit and j <= 4:
        if (i + j + score) % 3 == 0:
            score += j
            if score > 7:
                limit -= 1
        else:
            score -= i
        if score <= 3:
            limit += 1
            count += 1
        else:
            count += j % 2
        print(i, j, limit, score, count)
        j += 1
print("FINAL", limit, score, count)
```

</div>

---

## תרגיל 10 | לולאות מקוננות

שלוש לולאות ושינוי סף

מה הפלט המדויק שיודפס?

הכינו טבלת מעקב של i, j, k, total, gate, marks.

<div dir="ltr">

```python
total = 2
gate = 3
marks = 0
for i in range(1, 3):
    for j in range(1, 3):
        for k in range(j, j + 2):
            v = i + j * k
            if v % gate == 0:
                total += v
                if total % 2 == 0:
                    marks += k
            else:
                total -= j
            if total >= gate * 2:
                gate += 1
            elif total < 0:
                gate = 2
            if (total + marks) % 3 == 0:
                marks += 1
        print(i, j, total, gate, marks)
print("FINAL", total, gate, marks)
```

</div>

---

## תרגיל 11 | רשימות

קריאה ועדכון של תאים קודמים

מה הפלט המדויק שיודפס?

עקבו אחרי i, v, carry, numbers בכל איטרציה.

<div dir="ltr">

```python
numbers = [5, 2, 7, 4, 3]
carry = 1
for i in range(1, len(numbers)):
    v = numbers[i - 1] + numbers[i]
    if v % 2 == 0:
        numbers[i] += carry
        if numbers[i] > 6:
            carry += 2
    else:
        numbers[i - 1] -= 1
        carry += v % 3
    if numbers[i] < carry:
        numbers[i] = carry - numbers[i]
    else:
        carry -= 1
    print(i, v, carry, numbers)
print("FINAL", carry, numbers)
```

</div>

---

## תרגיל 12 | רשימות

פעולות על רשימה לאורך הלולאה

מה הפלט המדויק שיודפס?

עקבו אחרי i, item, total, values בכל איטרציה.

<div dir="ltr">

```python
values = [6, 1, 4, 3]
total = 0
for i in range(4):
    item = values.pop(0)
    if (item + total) % 2 == 0:
        values.append(item + i)
        if item > 3:
            total += item // 2
    else:
        values.insert(1, item - 1)
        total -= item % 3
    if values[-1] > total + 3:
        values[-1] -= 2
    else:
        total += 1
    print(i, item, total, values)
print("FINAL", total, values)
```

</div>

---

## תרגיל 13 | רשימות דו ממדיות

תא קודם באותה מטריצה

מה הפלט המדויק שיודפס?

עקבו אחרי i, j, v, total והמטריצה לאחר כל שינוי.

<div dir="ltr">

```python
matrix = [[3, 1, 4], [2, 5, 2]]
total = 1
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if j > 0:
            v += matrix[i][j - 1]
            if v % 2 == 0:
                total += 2
        else:
            total += v
        if i > 0 and v > matrix[i - 1][j]:
            matrix[i][j] = v - total % 3
        else:
            matrix[i][j] = v + total % 2
        print(i, j, v, total, matrix[i][j])
print("FINAL", total, matrix)
```

</div>

---

## תרגיל 14 | פונקציות

פלט בזמן קריאה וערך החזרה

מה הפלט המדויק שיודפס?

עקבו אחרי x, step בכל קריאה ואחרי a, b מחוץ לפונקציה.

<div dir="ltr">

```python
def adjust(x, step):
    x += step
    if x % 2 == 0:
        print("E", x)
        x //= 2
    else:
        print("O", x)
        x += 1
    return x - step

a = 5
b = adjust(a, 3)
print("A", a, b)
a = adjust(b + 1, 2)
print("B", a, b)
print(adjust(a + b, 1))
print("FINAL", a, b)
```

</div>

---

## תרגיל 15 | פונקציות ורשימות

שינוי רשימה מול עותק

מה הפלט המדויק שיודפס?

עקבו אחרי הרשימות בכל קריאה, ולא רק אחרי הערך המוחזר.

<div dir="ltr">

```python
def edit(items, n):
    items[0] += n
    copy = items[:]
    if items[0] % 2 == 0:
        items.append(n)
        copy[-1] -= n
    else:
        copy.append(items[0])
    print("IN", items, copy)
    return copy

first = [3, 8, 2]
second = first
third = edit(second, 1)
third = edit(third, 2)
print("FINAL", first, second, third)
```

</div>

---

## תרגיל 16 | רקורסיה

כניסה וחזרה מקריאות

מה הפלט המדויק שיודפס?

ציירו עץ קריאות ורשמו את n, acc, result בכל מסגרת.

<div dir="ltr">

```python
def trace(n, acc):
    print("IN", n, acc)
    if n <= 1:
        return acc + n
    if n % 2 == 0:
        result = trace(n // 2, acc + n)
    else:
        result = trace(n - 2, acc - 1)
    print("OUT", n, result)
    return result - n

print("FIRST", trace(6, 2))
print("SECOND", trace(5, 4))
```

</div>

---

## תרגיל 17 | אקדמיה · מילונים והפניות

הפניות לאותו ערך בתוך מילון

מה הפלט המדויק שיודפס?

עקבו אחרי catalog, alias, backup והקשרים בין הרשימות.

<div dir="ltr">

```python
catalog = {"a": [2, 5], "b": [4]}
alias = catalog["a"]
backup = catalog.copy()
for key in ("a", "b", "a"):
    current = catalog[key]
    if current[0] % 2 == 0:
        current.append(len(current))
        current[0] += 1
    else:
        catalog[key] = current + [current[0] - 1]
    print(key, current, catalog[key])
print("FINAL", catalog, alias, backup)
```

</div>

---

## תרגיל 18 | מחלקות וירושה

מצב משותף ודריסת מתודה

מה הפלט המדויק שיודפס?

הכינו טבלת מעקב נפרדת לכל אובייקט וגם למאפיין המחלקה.

<div dir="ltr">

```python
class Meter:
    changes = 0

    def __init__(self, value):
        self.value = value

    def update(self, amount):
        self.value += amount
        Meter.changes += 1
        return self.value

class LimitedMeter(Meter):
    def update(self, amount):
        if self.value + amount > 7:
            amount = 7 - self.value
        return super().update(amount)

a = Meter(2)
b = LimitedMeter(4)
c = b
for i in range(1, 4):
    print(i, a.update(i), c.update(i * 2), Meter.changes)
b.update(-3)
print("FINAL", a.value, b.value, c.value, Meter.changes)
```

</div>

</div>
