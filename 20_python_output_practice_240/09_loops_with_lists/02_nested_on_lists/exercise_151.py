# תרגיל 151 | חלוקה שלמה וסכום מצטבר
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים stock, batch, orders.
# רשמו גם את הערכים שלהם בסיום התוכנית.

stock = 8
batch = 8
orders = 1
numbers = [9, 5, 3, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (stock + orders) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, stock, batch, orders)
print("FINAL", stock, batch, orders)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 7 5 1
# 1 10 3 1
# 2 5 2 1
# 3 5 2 1
# FINAL 5 2 1
# LIST [9, 4, 3, 4]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: stock=5, batch=2, orders=1, numbers=[9, 4, 3, 4]
