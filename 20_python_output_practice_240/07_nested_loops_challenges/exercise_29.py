# תרגיל 29 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 8
expense = 5
days = 1

for i in range(1, 3):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
    print(i, income, expense, days)
print("FINAL", income, expense, days)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 10 5 8
# 2 18 14 12
# FINAL 18 14 12
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=18, expense=14, days=12
