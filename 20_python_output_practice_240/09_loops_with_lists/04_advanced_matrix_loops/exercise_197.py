# תרגיל 197 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 4
expense = 4
days = 1
matrix = [[4, 9, 5], [8, 5, 2]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            t = k - 1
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
            if (income + expense) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, income, expense, days)
print("FINAL", income, expense, days)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 15 9 11
# 1 10 9 20
# FINAL 10 9 20
# MATRIX [[6, 7, 5], [10, 3, 2]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=10, expense=9, days=20, matrix=[[6, 7, 5], [10, 3, 2]]
