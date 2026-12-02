# תרגיל 66 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 2
buffer = 3
rounds = 0

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
        j += 1
    print(i, total, buffer, rounds)
    i += 1
print("FINAL", total, buffer, rounds)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 10 5 12
# 2 16 8 22
# 3 17 11 32
# FINAL 17 11 32
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=17, buffer=11, rounds=32
