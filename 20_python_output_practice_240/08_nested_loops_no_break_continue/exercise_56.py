# תרגיל 56 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 6
cost = 3
refunds = 2

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
    i += 1
print("FINAL", balance, cost, refunds)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 12 6 8
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=12, cost=6, refunds=8
