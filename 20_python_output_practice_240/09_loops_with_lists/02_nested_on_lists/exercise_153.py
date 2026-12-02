# תרגיל 153 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 3
factor = 8
checks = 0
numbers = [6, 2, 9, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
        if (sum_value + checks) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, sum_value, factor, checks)
print("FINAL", sum_value, factor, checks)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 -3 9 1
# 1 -2 10 1
# 2 180 10 2
# 3 180 10 2
# FINAL 180 10 2
# LIST [6, 1, 9, 10]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=180, factor=10, checks=2, numbers=[6, 1, 9, 10]
