# תרגיל 55 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 8
best = 4
resets = 1

for i in range(1, 7):
    v = i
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
    print(i, streak, best, resets)
print("FINAL", streak, best, resets)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 9 9 1
# 2 10 10 2
# 3 0 10 4
# 4 1 10 5
# 5 2 10 6
# 6 0 10 8
# FINAL 0 10 8
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=0, best=10, resets=8
