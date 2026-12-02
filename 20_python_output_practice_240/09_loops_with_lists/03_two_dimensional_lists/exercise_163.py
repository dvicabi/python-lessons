# תרגיל 163 | שארית חלוקה ושינוי קצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, step, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 2
step = 3
count = 2
matrix = [[2, 7, 3], [6, 3, 9]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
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
        if total >= step:
            matrix[i][j] = v + count % 3
        else:
            matrix[i][j] = v - 1
print("FINAL", total, step, count)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 3 4 7
# MATRIX [[2, 9, 3], [7, 4, 8]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=3, step=4, count=7, matrix=[[2, 9, 3], [7, 4, 8]]
