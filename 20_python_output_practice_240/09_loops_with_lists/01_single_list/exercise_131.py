# תרגיל 131 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 6
batch = 7
orders = 1
numbers = [8, 4, 2, 2, 4]

for i in range(len(numbers)):
    v = numbers[i]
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
    if stock % 2 == 0:
        numbers[i] += orders % 4
    else:
        numbers[i] -= 1
    print(i, stock, batch, orders)
print("FINAL", stock, batch, orders)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 21 6 1
# 1 10 5 1
# 2 5 4 1
# 3 2 3 2
# 4 9 2 2
# FINAL 9 2 2
# LIST [7, 5, 1, 4, 3]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=9, batch=2, orders=2, numbers=[7, 5, 1, 4, 3]
