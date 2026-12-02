# תרגיל 128 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 3
weight = 4
flags = 1
numbers = [8, 4, 2, 2, 4, 8]

i = 0
while i < len(numbers):
    v = numbers[i]
    t = i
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
    if weight > flags:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    print(i, total, weight, flags)
    i += 1
print("FINAL", total, weight, flags)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 35 3 1
# 1 31 2 1
# 2 35 1 1
# 3 33 0 1
# 4 33 2 2
# 5 25 1 2
# FINAL 25 1 2
# LIST [10, 6, 0, 0, 2, 6]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=25, weight=1, flags=2, numbers=[10, 6, 0, 0, 2, 6]
