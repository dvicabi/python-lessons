# תרגיל 67 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 3
expense = 6
days = 1

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
        t = j - 1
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
# 1 8 7 2
# 2 10 7 6
# FINAL 10 7 6
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=10, expense=7, days=6
