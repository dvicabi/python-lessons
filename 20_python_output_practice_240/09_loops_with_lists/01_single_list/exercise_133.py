# תרגיל 133 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 8
factor = 7
checks = 0
numbers = [5, 1, 8, 8, 1]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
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
    if sum_value % 2 == 0:
        numbers[i] += checks % 4
    else:
        numbers[i] -= 1
    print(i, sum_value, factor, checks)
print("FINAL", sum_value, factor, checks)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 8 7 0
# 1 8 7 0
# 2 1 7 1
# 3 59 7 2
# 4 61 8 2
# FINAL 61 8 2
# LIST [5, 1, 7, 7, 0]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=61, factor=8, checks=2, numbers=[5, 1, 7, 7, 0]
