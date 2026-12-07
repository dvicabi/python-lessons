# -*- coding: utf-8 -*-
# תרגיל 13 | רשימות דו ממדיות | תא קודם באותה מטריצה
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי i, j, v, total והמטריצה לאחר כל שינוי.

matrix = [[3, 1, 4], [2, 5, 2]]
total = 1
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if j > 0:
            v += matrix[i][j - 1]
            if v % 2 == 0:
                total += 2
        else:
            total += v
        if i > 0 and v > matrix[i - 1][j]:
            matrix[i][j] = v - total % 3
        else:
            matrix[i][j] = v + total % 2
        print(i, j, v, total, matrix[i][j])
print("FINAL", total, matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 0 3 4 3
# 0 1 4 6 4
# 0 2 8 8 8
# 1 0 2 10 2
# 1 1 7 10 6
# 1 2 8 12 8
# FINAL 12 [[3, 4, 8], [2, 6, 8]]
# <<< END EXPECTED OUTPUT
