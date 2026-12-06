capacity = int(input())
n = int(input())
remaining = capacity
accepted = 0
rejected = 0
for index in range(n):
    weight = int(input())
    if weight <= remaining:
        remaining = remaining - weight
        accepted = accepted + 1
    else:
        rejected = rejected + 1
print(accepted, rejected, remaining)
