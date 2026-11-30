# פתרונות לדוגמה | אתגרי בונוס בלולאות מקוננות

כל פתרון הוא דרך אחת בלבד.

השוו את ההתנהגות לקלט ולדרישות, לא את מבנה הקוד.

## 01. אתגר גמר: חיפוש הרכב עודף

**קוד הפתרון:**

```python
due = int(input())
stock1 = int(input())
stock2 = int(input())
stock5 = int(input())
best = -1
best1 = 0
best2 = 0
best5 = 0
for a in range(stock1 + 1):
    for b in range(stock2 + 1):
        for c in range(stock5 + 1):
            if a + b * 2 + c * 5 == due:
                count = a + b + c
                if best == -1 or count < best:
                    best = count
                    best1 = a
                    best2 = b
                    best5 = c
if best == -1:
    print("NONE")
else:
    print(best1, best2, best5, best)
```

**דוגמה 1: קלט**

```text
6
0
3
1
```

**פלט:**

```text
0 3 0 3
```

**דוגמה 2: קלט**

```text
1
0
3
1
```

**פלט:**

```text
NONE
```

**דוגמה 3: קלט**

```text
0
0
0
0
```

**פלט:**

```text
0 0 0 0
```

---

## 02. אתגר גמר: תכנון ייצור שלוש חלופות

**קוד הפתרון:**

```python
stock_a = int(input())
stock_b = int(input())
time = int(input())
best_a = 0
best_b = 0
best_c = 0
best_value = 0
best_time = 0
for a in range(5):
    for b in range(5):
        for c in range(5):
            need_a = a * 2 + b + c * 3
            need_b = a + b * 3 + c * 2
            hours = a * 2 + b + c * 3
            value = a * 5 + b * 7 + c * 9
            if need_a <= stock_a and need_b <= stock_b and hours <= time:
                if value > best_value or (value == best_value and hours < best_time):
                    best_a = a
                    best_b = b
                    best_c = c
                    best_value = value
                    best_time = hours
print(best_a, best_b, best_c)
print(best_value, best_time)
```

**דוגמה 1: קלט**

```text
9
7
8
```

**פלט:**

```text
2 1 1
26 8
```

**דוגמה 2: קלט**

```text
0
0
0
```

**פלט:**

```text
0 0 0
0 0
```

---

[חזרה לתרגילים](README.md) · [חזרה למאגר](../README.md)
