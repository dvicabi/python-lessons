# תרגיל 28 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 7
buffer = 8
rounds = 0

for i in range(1, 4):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
# 1 17 11 8
# 2 26 14 16
# 3 32 17 24
# FINAL 32 17 24
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=32, buffer=17, rounds=24
