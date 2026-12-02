# תרגיל 149 | בדיקת הפרשים משתנים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים high, low, changes.
# רשמו גם את הערכים שלהם בסיום התוכנית.

high = 6
low = 8
changes = 2
numbers = [3, 8, 6, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (high + changes) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
print("FINAL", high, low, changes)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 15 10 9
# LIST [3, 7, 8, 9]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: high=15, low=10, changes=9, numbers=[3, 7, 8, 9]
