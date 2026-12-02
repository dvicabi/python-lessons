# תרגיל 25 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 4
factor = 5
checks = 0

for i in range(1, 3):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
            t = k - 1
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
# 1 18 4 3
# 2 28 2 5
# FINAL 28 2 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=28, factor=2, checks=5
