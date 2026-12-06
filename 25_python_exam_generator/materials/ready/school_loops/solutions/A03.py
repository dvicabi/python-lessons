amount = int(input())
count = 0
total = 0
while amount != -1:
    count = count + 1
    total = total + amount
    amount = int(input())
print(count, total)
