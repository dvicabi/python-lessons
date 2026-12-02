# תרגיל 64 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 8
lower = 6
count = 1

i = 2
while i <= 7:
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
    i += 2
print("FINAL", upper, lower, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 8 8 4
# 4 8 10 5
# 6 10 10 5
# FINAL 10 10 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=10, lower=10, count=5
