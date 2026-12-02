# תרגיל 55 | ספירת רצפים ותיקון ערך
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים streak, best, resets.
# רשמו גם את הערכים שלהם בסיום התוכנית.

streak = 5
best = 6
resets = 1

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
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
# 1 1 6 4
# 2 1 6 8
# FINAL 1 6 8
# <<< END EXPECTED OUTPUT
# ערכים סופיים: streak=1, best=6, resets=8
