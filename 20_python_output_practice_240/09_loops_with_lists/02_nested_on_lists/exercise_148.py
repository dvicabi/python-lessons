# תרגיל 148 | תלות במיקום ובערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, weight, flags.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 5
weight = 5
flags = 1
numbers = [9, 5, 3, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
        if (total + flags) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, total, weight, flags)
print("FINAL", total, weight, flags)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 27 2 2
# 1 35 0 2
# 2 33 2 2
# 3 33 2 2
# FINAL 33 2 2
# LIST [9, 6, 1, 0]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=33, weight=2, flags=2, numbers=[9, 6, 1, 0]
