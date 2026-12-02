# תרגיל 159 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 2
pending = 8
done = 0
numbers = [6, 2, 9, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        t = j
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
        if (total + done) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, total, pending, done)
print("FINAL", total, pending, done)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 8 30 8
# 1 10 48 14
# 2 14 48 16
# 3 14 48 16
# FINAL 14 48 16
# LIST [6, 3, 11, 12]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=14, pending=48, done=16, numbers=[6, 3, 11, 12]
