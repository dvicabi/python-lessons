# תרגיל 61 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 4
batch = 6
orders = 1

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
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
    i += 1
print("FINAL", stock, batch, orders)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 15 10 2
# 2 20 7 4
# FINAL 20 7 4
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=20, batch=7, orders=4
