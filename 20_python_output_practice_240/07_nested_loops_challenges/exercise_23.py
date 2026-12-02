# תרגיל 23 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 2
batch = 5
orders = 1

for i in range(1, 3):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
    print(i, stock, batch, orders)
print("FINAL", stock, batch, orders)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 8 6 3
# 2 18 10 5
# FINAL 18 10 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=18, batch=10, orders=5
