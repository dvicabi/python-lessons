# תרגיל 66 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 5
buffer = 7
rounds = 0

for i in range(9, 0, -2):
    v = i
    if (v + total) % 3 != 0:
        total += v
        if total > buffer:
            if total % 2 == 0:
                rounds += 2
            else:
                buffer += 1
    else:
        total -= 2
    if total - buffer > rounds:
        total -= rounds
        buffer += 1
    else:
        rounds += 1
    print(i, total, buffer, rounds)
print("FINAL", total, buffer, rounds)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 9 12 8 2
# 7 17 10 2
# 5 18 11 4
# 3 12 12 4
# 1 13 13 5
# FINAL 13 13 5
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=13, buffer=13, rounds=5
