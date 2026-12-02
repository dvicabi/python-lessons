# תרגיל 134 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 2
lower = 4
count = 1
numbers = [8, 4, 2, 2, 4, 8]

i = 0
while i < len(numbers):
    v = numbers[i]
    if upper >= lower:
        if v % 3 == 0:
            upper -= v
        else:
            lower += v
    else:
        upper += 2
    if upper == lower:
        count += 3
    elif upper < lower:
        count += 1
        lower -= 2
    else:
        upper -= 1
    if count > 5:
        count -= 3
    if lower > count:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    print(i, upper, lower, count)
    i += 1
print("FINAL", upper, lower, count)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 4 4 4
# 1 4 6 5
# 2 6 6 5
# 3 6 6 3
# 4 6 8 4
# 5 8 8 4
# FINAL 8 8 4
# LIST [6, 6, 4, 4, 6, 10]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=8, lower=8, count=4, numbers=[6, 6, 4, 4, 6, 10]
