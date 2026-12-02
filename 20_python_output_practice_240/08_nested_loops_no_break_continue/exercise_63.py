# תרגיל 63 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 6
factor = 6
checks = 0

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
        t = j - 1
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
# 1 6 6 0
# 2 24 3 3
# FINAL 24 3 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=24, factor=3, checks=3
