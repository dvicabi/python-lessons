# תרגיל 157 | תלות הדדית בין שלושה ערכים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים income, expense, days.
# רשמו גם את הערכים שלהם בסיום התוכנית.

income = 7
expense = 8
days = 1
numbers = [9, 5, 3, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (income + days) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, income, expense, days)
print("FINAL", income, expense, days)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 24 8 7
# 1 18 15 10
# 2 19 15 11
# 3 19 15 11
# FINAL 19 15 11
# LIST [9, 4, 3, 4]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: income=19, expense=15, days=11, numbers=[9, 4, 3, 4]
