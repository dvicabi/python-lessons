# תרגיל 20 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 6
weight = 8
flags = 1

for i in range(1, 4):
    j = 1
    while j <= i + 1:
        v = i * j
        t = j - 1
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
print("FINAL", total, weight, flags)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 12 8 1
# 2 72 8 2
# 3 168 10 4
# FINAL 168 10 4
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=168, weight=10, flags=4
