# תרגיל 61 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 5
batch = 3
orders = 1

i = 1
while i <= 8:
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
    if orders % 2 == 0:
        i += 2
    else:
        i += 1
print("FINAL", stock, batch, orders)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 2 5 2
# 3 10 7 2
# 5 6 9 3
# 6 3 8 4
# 8 19 7 4
# FINAL 19 7 4
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=19, batch=7, orders=4
