```python
n = 735248
result = 0
while n > 0:
    d = n % 10
    if d % 2 == 0:
        if d > 5:
            d -= 1
        result = result * 10 + d
    elif d == 3:
        result = result * 10
    n //= 10
print(result)
```
