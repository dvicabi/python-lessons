# תרגיל 177 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 2
expense = 3
days = 1
matrix = [[3, 8, 4], [7, 4, 1]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        t = j
        if v + t > expense:
            income += v
            if income % 4 == 0:
                expense += days
        else:
            days += 1
        if income > 2 * expense:
            income -= expense
            days += 2
        elif income < expense:
            expense -= 1
        if days % 2 == 1:
            income += 1
        if income >= expense:
            matrix[i][j] = v + days % 3
        else:
            matrix[i][j] = v - 1
    print(i, income, expense, days)
print("FINAL", income, expense, days)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 12 6 4
# 1 8 6 10
# FINAL 8 6 10
# MATRIX [[5, 9, 5], [7, 4, 2]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=8, expense=6, days=10, matrix=[[5, 9, 5], [7, 4, 2]]
