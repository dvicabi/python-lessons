# תרגיל 26 | עדכון גבולות לפי מצב
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים upper, lower, count.
# רשמו גם את הערכים שלהם בסיום התוכנית.

upper = 5
lower = 8
count = 1

for i in range(1, 4):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
# 1 10 9 5
# 2 13 17 3
# 3 13 14 5
# FINAL 13 14 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: upper=13, lower=14, count=5
