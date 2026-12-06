n = int(input())
current = 0
best = 0
previous = 0
for index in range(n):
    value = int(input())
    if index == 0 or value <= previous:
        current = 1
    else:
        current = current + 1
    if current > best:
        best = current
    previous = value
print(best)
