# תרגיל 186 | איזון יתרה והוצאה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים balance, cost, refunds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

balance = 7
cost = 7
refunds = 2
matrix = [[9, 5, 1], [4, 1, 7], [8, 6, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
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
            if (balance + cost) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", balance, cost, refunds)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 92 9 4
# MATRIX [[6, 6, 0], [1, 2, 6], [5, 3, 1]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: balance=92, cost=9, refunds=4, matrix=[[6, 6, 0], [1, 2, 6], [5, 3, 1]]
