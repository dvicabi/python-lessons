# תרגיל 21 | בדיקת הפרשים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים high, low, changes.
# רשמו גם את הערכים שלהם בסיום התוכנית.

high = 7
low = 5
changes = 2

for i in range(1, 3):
    j = 1
    while j <= i + 1:
        v = i * j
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
        j += 1
print("FINAL", high, low, changes)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 5 2 13
# <<< END EXPECTED OUTPUT
# ערכים סופיים: high=5, low=2, changes=13
