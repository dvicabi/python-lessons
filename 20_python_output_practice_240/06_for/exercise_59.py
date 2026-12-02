# תרגיל 59 | בדיקת הפרשים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים high, low, changes.
# רשמו גם את הערכים שלהם בסיום התוכנית.

high = 5
low = 4
changes = 2

for i in range(1, 7):
    v = i
    if v > high:
        high = v
        if low > high:
            low = high - 1
    elif v < low:
        low = v
    else:
        changes += 1
    if high - low >= 4:
        changes += 2
        high -= 1
    else:
        low += 1
print("FINAL", high, low, changes)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 6 6 7
# <<< END EXPECTED OUTPUT
# ערכים סופיים: high=6, low=6, changes=7
