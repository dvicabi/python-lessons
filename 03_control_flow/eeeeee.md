```python
left = 2
right = 19
while left < right:
    if (left + right) % 3 == 0:
        left += 3
        if left % 2 == 1:
            right -= 2
    else:
        right -= 3

    if right - left < 5:
        left += 1
    print(left, right)
```
