weight = int(input())
items = int(input())
if weight <= 0 or items <= 0:
    print("INVALID")
elif weight > 5000 or items > 10:
    print("MANUAL")
else:
    print("AUTO")
