# תרגיל 63 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 7
factor = 3
checks = 0

i = 1
while i <= 6:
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
    i += 1
print("FINAL", sum_value, factor, checks)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 7 3 0
# 2 6 3 1
# 3 6 3 1
# 4 20 3 2
# 5 22 4 2
# 6 19 4 3
# FINAL 19 4 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=19, factor=4, checks=3
