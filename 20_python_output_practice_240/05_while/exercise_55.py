# תרגיל 55 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 6
best = 3
resets = 1

i = 1
while i <= 6:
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
    i += 1
print("FINAL", streak, best, resets)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 7 7 1
# 2 8 8 2
# 3 0 8 4
# 4 1 8 5
# 5 2 8 6
# 6 0 8 8
# FINAL 0 8 8
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=0, best=8, resets=8
