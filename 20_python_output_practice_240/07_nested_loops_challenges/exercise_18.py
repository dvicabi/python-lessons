# תרגיל 18 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 4
cost = 8
refunds = 2

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
print("FINAL", balance, cost, refunds)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 13 6 6
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=13, cost=6, refunds=6
