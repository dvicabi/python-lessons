identifier = input()
total = 0
position = 0
for character in identifier:
    if position % 2 == 0:
        weight = 1
    else:
        weight = 3
    total = total + int(character) * weight
    position = position + 1
print(total % 10)
