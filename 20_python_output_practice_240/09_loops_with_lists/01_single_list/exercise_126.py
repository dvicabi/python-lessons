# תרגיל 126 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 8
cost = 4
refunds = 2
numbers = [2, 7, 5, 5, 7, 2]

i = 0
while i < len(numbers):
    v = numbers[i]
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
    if cost > refunds:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    i += 1
print("FINAL", balance, cost, refunds)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 14 6 3
# LIST [4, 9, 3, 7, 9, 4]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=14, cost=6, refunds=3, numbers=[4, 9, 3, 7, 9, 4]
