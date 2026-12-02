# תרגיל 139 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 7
pending = 7
done = 0
numbers = [5, 1, 8, 8, 1]

for i in range(len(numbers)):
    v = numbers[i]
    t = i
    if (total + t) % 2 == 0:
        pending += v
        if pending > 8:
            pending -= 4
            done += 1
    else:
        total += 3
    if pending >= total:
        done += 2
        total += 1
    elif done > 2:
        total -= done
    else:
        pending += 1
    if total < 0:
        total = 0
    if total % 2 == 0:
        numbers[i] += done % 4
    else:
        numbers[i] -= 1
    print(i, total, pending, done)
print("FINAL", total, pending, done)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 10 8 0
# 1 13 9 0
# 2 16 10 0
# 3 19 11 0
# 4 22 12 0
# FINAL 22 12 0
# LIST [5, 0, 8, 7, 1]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=22, pending=12, done=0, numbers=[5, 0, 8, 7, 1]
