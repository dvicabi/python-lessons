# תרגיל 129 | בדיקת הפרשים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים high, low, changes.
# רשמו גם את הערכים שלהם בסיום התוכנית.

high = 4
low = 7
changes = 2
numbers = [2, 7, 5, 5, 7]

for i in range(len(numbers)):
    v = numbers[i]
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
    if high % 2 == 0:
        numbers[i] += changes % 4
    else:
        numbers[i] -= 1
print("FINAL", high, low, changes)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 7 6 6
# LIST [4, 7, 6, 7, 6]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: high=7, low=6, changes=6, numbers=[4, 7, 6, 7, 6]
