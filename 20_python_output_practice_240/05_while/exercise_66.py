# תרגיל 66 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 3
buffer = 6
rounds = 0

i = 2
while i <= 9:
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
    if total >= buffer:
        i += 1
    else:
        i += 3
print("FINAL", total, buffer, rounds)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 2 5 6 1
# 5 7 7 3
# 6 10 9 3
# 7 14 11 3
# 8 17 12 5
# 9 19 13 7
# FINAL 19 13 7
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=19, buffer=13, rounds=7
