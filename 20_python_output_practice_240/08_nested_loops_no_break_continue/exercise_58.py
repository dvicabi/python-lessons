# תרגיל 58 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 8
weight = 3
flags = 1

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
            t = k - 1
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
        j += 1
    print(i, total, weight, flags)
    i += 1
print("FINAL", total, weight, flags)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 13 -1 1
# 2 -26 -3 1
# 3 -133 -7 1
# FINAL -133 -7 1
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=-133, weight=-7, flags=1
