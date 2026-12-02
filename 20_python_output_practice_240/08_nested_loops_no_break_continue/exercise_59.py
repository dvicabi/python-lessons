# תרגיל 59 | בדיקת הפרשים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים high, low, changes.
# רשמו גם את הערכים שלהם בסיום התוכנית.

high = 2
low = 6
changes = 2

i = 1
while i <= 2:
    for j in range(1, i + 2):
        v = i + 2 * j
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
    i += 1
print("FINAL", high, low, changes)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 8 7 3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: high=8, low=7, changes=3
