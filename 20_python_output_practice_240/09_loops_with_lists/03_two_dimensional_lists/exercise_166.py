# תרגיל 166 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 5
cost = 6
refunds = 2
matrix = [[8, 4, 9], [3, 9, 6], [7, 5, 3]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if balance >= cost:
            matrix[i][j] = v + refunds % 3
        else:
            matrix[i][j] = v - 1
print("FINAL", balance, cost, refunds)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 28 9 5
# MATRIX [[7, 3, 8], [2, 8, 7], [9, 7, 5]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=28, cost=9, refunds=5, matrix=[[7, 3, 8], [2, 8, 7], [9, 7, 5]]
