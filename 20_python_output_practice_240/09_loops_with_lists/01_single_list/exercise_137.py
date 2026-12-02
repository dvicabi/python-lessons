# תרגיל 137 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 5
expense = 7
days = 1
numbers = [8, 4, 2, 2, 4]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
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
    if income % 2 == 0:
        numbers[i] += days % 4
    else:
        numbers[i] -= 1
    print(i, income, expense, days)
print("FINAL", income, expense, days)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 14 7 1
# 1 14 7 2
# 2 15 7 3
# 3 8 7 6
# 4 12 12 6
# FINAL 12 12 6
# LIST [9, 6, 1, 4, 6]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=12, expense=12, days=6, numbers=[9, 6, 1, 4, 6]
