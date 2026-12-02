# תרגיל 168 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 7
weight = 6
flags = 1
matrix = [[3, 8, 4], [7, 4, 1], [2, 9, 7]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
        if t % 2 == 0:
            total += v * weight
            if total % 3 == 0:
                flags += 1
        else:
            total -= v
        if flags > 1 and v < 6:
            weight += 2
        elif total % 2 != 0:
            weight -= 1
        if total >= weight:
            matrix[i][j] = v + flags % 3
        else:
            matrix[i][j] = v - 1
    print(i, total, weight, flags)
print("FINAL", total, weight, flags)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 33 6 2
# 1 78 9 4
# 2 157 9 5
# FINAL 157 9 5
# MATRIX [[4, 9, 6], [7, 4, 2], [4, 11, 9]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=157, weight=9, flags=5, matrix=[[4, 9, 6], [7, 4, 2], [4, 11, 9]]
