# תרגיל 191 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 5
batch = 4
orders = 1
matrix = [[1, 6, 2], [5, 2, 8]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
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
            if (stock + batch) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, stock, batch, orders)
print("FINAL", stock, batch, orders)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 1 10 5
# 1 5 16 9
# FINAL 5 16 9
# MATRIX [[1, 6, 0], [5, 2, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=5, batch=16, orders=9, matrix=[[1, 6, 0], [5, 2, 6]]
