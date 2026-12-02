# תרגיל 183 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 4
step = 4
count = 2
matrix = [[3, 8, 4], [7, 4, 1]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            if (v + total) % 4 == 0:
                total += step
                if step % 2 == 0:
                    count += 2
                else:
                    count += 1
            elif v % 2 == 0:
                step += 2
            else:
                total -= v
            if count > 2:
                step = step % 5 + 1
            else:
                total += 1
            if (total + step) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", total, step, count)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL -31 4 5
# MATRIX [[3, 10, 6], [9, 6, 1]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=-31, step=4, count=5, matrix=[[3, 10, 6], [9, 6, 1]]
