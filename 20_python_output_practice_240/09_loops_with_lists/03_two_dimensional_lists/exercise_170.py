# תרגיל 170 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 2
y = 6
switches = 0
matrix = [[7, 3, 8], [2, 8, 5], [6, 4, 2]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if (x + v) % 2 == 0:
            x += y
            if x % 3 == 0:
                y += 2
            else:
                switches += 1
        else:
            y -= v
        if (y + switches) % 2 != 0:
            x -= 2
        else:
            switches += 2
        if x >= y:
            matrix[i][j] = v + switches % 3
        else:
            matrix[i][j] = v - 1
    print(i, x, y, switches)
print("FINAL", x, y, switches)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 -6 -4 3
# 1 -16 -9 9
# 2 -31 -15 10
# FINAL -31 -15 10
# MATRIX [[7, 5, 7], [1, 7, 4], [5, 3, 1]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=-31, y=-15, switches=10, matrix=[[7, 5, 7], [1, 7, 4], [5, 3, 1]]
