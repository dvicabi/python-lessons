# תרגיל 64 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 7
lower = 3
count = 1

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
        j += 1
    print(i, upper, lower, count)
    i += 1
print("FINAL", upper, lower, count)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 1 4 4
# 2 0 0 5
# 3 5 5 5
# FINAL 5 5 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=5, lower=5, count=5
