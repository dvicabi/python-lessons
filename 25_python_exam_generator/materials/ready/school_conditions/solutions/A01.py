balance = 48
bonus = 0
if balance < 50:
    balance = balance + 8
    bonus = 1
if balance >= 55:
    balance = balance - 6
else:
    bonus = bonus + 2
print(balance, bonus)
