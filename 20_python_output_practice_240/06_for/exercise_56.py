# תרגיל 56 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 2
cost = 7
refunds = 2

for i in range(7, 0, -1):
    v = i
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
print("FINAL", balance, cost, refunds)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 47 9 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=47, cost=9, refunds=3
