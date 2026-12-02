# תרגיל 189 | בדיקת הפרשים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים high, low, changes.
# רשמו גם את הערכים שלהם בסיום התוכנית.

high = 3
low = 4
changes = 2
matrix = [[6, 2, 7], [1, 7, 4]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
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
            if (high + low) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", high, low, changes)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 6 2 27
# MATRIX [[6, 2, 9], [1, 5, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: high=6, low=2, changes=27, matrix=[[6, 2, 9], [1, 5, 6]]
