branch = input()
shipment = input()
grams = int(input())
print(branch + "/" + shipment)
kilograms = grams // 1000
remaining_grams = grams % 1000
print(kilograms, remaining_grams)
