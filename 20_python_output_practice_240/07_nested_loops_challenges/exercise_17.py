# תרגיל 17 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 3
best = 5
resets = 1

for i in range(1, 3):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
    print(i, streak, best, resets)
print("FINAL", streak, best, resets)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 5 5 1
# 2 0 8 3
# FINAL 0 8 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=0, best=8, resets=3
