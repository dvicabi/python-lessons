# תרגיל 64 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 3
lower = 7
count = 1

for i in range(7, 0, -1):
    v = i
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
    print(i, upper, lower, count)
print("FINAL", upper, lower, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 7 5 5 2
# 6 -1 3 3
# 5 1 1 4
# 4 1 3 5
# 3 3 3 5
# 2 3 3 3
# 1 3 2 4
# FINAL 3 2 4
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=3, lower=2, count=4
