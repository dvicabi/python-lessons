# תרגיל 190 | עדכון לפי זוגיות של שני משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים x, y, switches.
# רשמו גם את הערכים שלהם בסיום התוכנית.

x = 4
y = 7
switches = 0
matrix = [[8, 4, 9], [3, 9, 6], [7, 5, 3]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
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
            if (x + y) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, x, y, switches)
print("FINAL", x, y, switches)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 -43 -67 13
# 1 -168 -137 28
# 2 -305 -201 47
# FINAL -305 -201 47
# MATRIX [[9, 3, 12], [6, 12, 5], [10, 8, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: x=-305, y=-201, switches=47, matrix=[[9, 3, 12], [6, 12, 5], [10, 8, 6]]
