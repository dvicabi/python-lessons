length = 7
total = 0
for position in range(1, length + 1):
    if position % 2 == 1:
        total = total + 5
    else:
        total = total + 10
print(total)
