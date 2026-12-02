# תרגיל 171 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 3
batch = 3
orders = 1
matrix = [[9, 5, 1], [4, 1, 7]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if stock >= v:
            stock //= 2
            if stock < batch:
                orders += 1
        else:
            stock += v + batch
        if v % 2 == 0 and batch > 0:
            batch -= 1
        else:
            batch += 2
        if orders % 3 == 0:
            stock += 1
        if stock >= batch:
            matrix[i][j] = v + orders % 3
        else:
            matrix[i][j] = v - 1
    print(i, stock, batch, orders)
print("FINAL", stock, batch, orders)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 3 9 2
# 1 5 12 3
# FINAL 5 12 3
# MATRIX [[10, 6, 0], [6, 0, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=5, batch=12, orders=3, matrix=[[10, 6, 0], [6, 0, 6]]
