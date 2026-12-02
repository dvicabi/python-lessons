# תרגיל 145 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 2
best = 8
resets = 1
numbers = [9, 5, 3, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (streak + resets) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, streak, best, resets)
print("FINAL", streak, best, resets)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 0 8 6
# 1 2 8 8
# 2 3 8 9
# 3 3 8 9
# FINAL 3 8 9
# LIST [9, 4, 5, 6]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=3, best=8, resets=9, numbers=[9, 4, 5, 6]
