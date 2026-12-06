minutes = int(input())
if minutes <= 15:
    price = 0
elif minutes <= 60:
    price = 8
else:
    extra_blocks = (minutes - 60 + 29) // 30
    price = 8 + 3 * extra_blocks
    if price > 23:
        price = 23
print(price)
