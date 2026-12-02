# תרגיל 67 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 6
expense = 4
days = 1

for i in range(1, 7):
    v = i
    t = i - 1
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
# 1 6 4 2
# 2 7 4 3
# 3 7 4 5
# 4 8 4 7
# 5 10 4 9
# 6 17 13 9
# FINAL 17 13 9
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=17, expense=13, days=9
