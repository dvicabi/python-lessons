# תרגיל 58 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 4
weight = 7
flags = 1

for i in range(9, 0, -2):
    v = i
    t = i - 1
    if t % 2 == 0:
        total += v * weight
        if total % 3 == 0:
            flags += 1
    else:
        total -= v
    if flags > 1 and v < 6:
        weight += 2
    elif total % 2 != 0:
        weight -= 1
    print(i, total, weight, flags)
print("FINAL", total, weight, flags)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 9 67 6 1
# 7 109 5 1
# 5 134 5 1
# 3 149 4 1
# 1 153 6 2
# FINAL 153 6 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=153, weight=6, flags=2
