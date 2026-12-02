# תרגיל 56 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 7
cost = 6
refunds = 2

i = 2
while i <= 7:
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
    i += 2
print("FINAL", balance, cost, refunds)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 16 6 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=16, cost=6, refunds=3
