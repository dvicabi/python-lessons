```python
a = 5
b = 4
for i in range(1, 7):
    if (a + i) % 2 == 0:
        a += i
        if a > 7:
            b -= 2
        else:
            b += 3
    else:
        a -= 2
        b += i
    if b % 3 == 0:
        print(a, end=" ")
    else:
        print(b, end=" ")
```
