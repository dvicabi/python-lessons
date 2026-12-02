# תרגיל 125 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 7
best = 7
resets = 1
numbers = [8, 4, 2, 2, 4]

for i in range(len(numbers)):
    v = numbers[i]
    if v % 3 != 0:
        streak += 1
        if streak > best:
            best = streak
    else:
        streak = 0
        resets += 1
    if best % 2 == 0:
        resets += 1
    elif streak == 0:
        best += 1
    if streak % 2 == 0:
        numbers[i] += resets % 4
    else:
        numbers[i] -= 1
    print(i, streak, best, resets)
print("FINAL", streak, best, resets)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 8 8 2
# 1 9 9 2
# 2 10 10 3
# 3 11 11 3
# 4 12 12 4
# FINAL 12 12 4
# LIST [10, 3, 5, 1, 4]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=12, best=12, resets=4, numbers=[10, 3, 5, 1, 4]
