# תרגיל 146 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 3
cost = 5
refunds = 2
numbers = [3, 8, 6, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        if v <= balance:
            balance -= v
            if balance < cost:
                refunds += 1
                balance += 3
        else:
            cost += 2
        if cost % 3 == 0 or balance < 4:
            balance += cost
        else:
            cost -= 1
        if (balance + refunds) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
print("FINAL", balance, cost, refunds)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 4 9 4
# LIST [3, 9, 6, 7]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=4, cost=9, refunds=4, numbers=[3, 9, 6, 7]
