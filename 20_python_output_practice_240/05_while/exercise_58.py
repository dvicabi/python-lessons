# תרגיל 58 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 2
weight = 6
flags = 1

i = 2
while i <= 9:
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
    if total >= weight:
        i += 1
    else:
        i += 3
print("FINAL", total, weight, flags)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 0 6 1
# 5 30 8 2
# 6 24 8 2
# 7 80 8 2
# 8 72 8 2
# 9 144 8 3
# FINAL 144 8 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=144, weight=8, flags=3
