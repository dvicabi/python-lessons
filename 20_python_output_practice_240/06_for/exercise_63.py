# תרגיל 63 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 2
factor = 4
checks = 0

for i in range(1, 7):
    v = i
    t = i - 1
    if v % 2 == 0:
        checks += 1
        if checks % 2 == 0:
            sum_value += v * factor
        else:
            sum_value -= v
    else:
        factor += 1
    if sum_value % 5 == 0 or t > 2:
        sum_value += checks
    else:
        factor -= 1
    if factor < 1:
        factor = 1
    print(i, sum_value, factor, checks)
print("FINAL", sum_value, factor, checks)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 2 4 0
# 2 1 4 1
# 3 1 4 1
# 4 19 4 2
# 5 21 5 2
# 6 18 5 3
# FINAL 18 5 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=18, factor=5, checks=3
