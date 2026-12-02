# תרגיל 61 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 7
batch = 4
orders = 1

for i in range(2, 11, 2):
    v = i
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
# 2 3 3 2
# 4 10 2 2
# 6 5 1 2
# 8 14 0 2
# 10 7 2 2
# FINAL 7 2 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=7, batch=2, orders=2
