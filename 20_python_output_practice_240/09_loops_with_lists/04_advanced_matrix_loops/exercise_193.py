# תרגיל 193 | סכום תלוי במונה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים sum_value, factor, checks.
# רשמו גם את הערכים שלהם בסיום התוכנית.

sum_value = 7
factor = 4
checks = 0
matrix = [[5, 1, 6], [9, 6, 3]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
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
            if (sum_value + factor) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, sum_value, factor, checks)
print("FINAL", sum_value, factor, checks)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 34 2 4
# 1 43 1 8
# FINAL 43 1 8
# MATRIX [[7, 1, 8], [7, 4, 5]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: sum_value=43, factor=1, checks=8, matrix=[[7, 1, 8], [7, 4, 5]]
