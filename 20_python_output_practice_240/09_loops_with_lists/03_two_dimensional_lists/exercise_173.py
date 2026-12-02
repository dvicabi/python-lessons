# תרגיל 173 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 5
factor = 3
checks = 0
matrix = [[4, 9, 5], [8, 5, 2]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if sum_value >= factor:
            matrix[i][j] = v + checks % 3
        else:
            matrix[i][j] = v - 1
    print(i, sum_value, factor, checks)
print("FINAL", sum_value, factor, checks)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 1 2 1
# 1 18 1 3
# FINAL 18 1 3
# MATRIX [[3, 8, 4], [10, 7, 2]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=18, factor=1, checks=3, matrix=[[3, 8, 4], [10, 7, 2]]
