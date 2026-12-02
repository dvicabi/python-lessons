# תרגיל 169 | בדיקת הפרשים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים high, low, changes.
# רשמו גם את הערכים שלהם בסיום התוכנית.

high = 8
low = 3
changes = 2
matrix = [[5, 1, 6], [9, 6, 3]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if v > high:
            high = v
            if low > high:
                low = high - 1
        elif v < low:
            low = v
        else:
            changes += 1
        if high - low >= 4:
            changes += 2
            high -= 1
        else:
            low += 1
        if high >= low:
            matrix[i][j] = v + changes % 3
        else:
            matrix[i][j] = v - 1
print("FINAL", high, low, changes)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 6 1 18
# MATRIX [[7, 2, 7], [9, 6, 3]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: high=6, low=1, changes=18, matrix=[[7, 2, 7], [9, 6, 3]]
