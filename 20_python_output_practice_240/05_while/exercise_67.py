# תרגיל 67 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 4
expense = 3
days = 1

i = 1
while i <= 6:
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
    i += 1
print("FINAL", income, expense, days)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 4 3 2
# 2 5 3 3
# 3 9 6 3
# 4 8 6 5
# 5 8 6 7
# 6 9 6 9
# FINAL 9 6 9
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=9, expense=6, days=9
