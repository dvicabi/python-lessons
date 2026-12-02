# תרגיל 136 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 4
buffer = 4
rounds = 0
numbers = [5, 1, 8, 8, 1, 5]

i = 0
while i < len(numbers):
    v = numbers[i]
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
    if buffer > rounds:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    print(i, total, buffer, rounds)
    i += 1
print("FINAL", total, buffer, rounds)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 2 4 1
# 1 0 4 2
# 2 8 4 5
# 3 9 5 7
# 4 10 5 10
# 5 8 5 11
# FINAL 8 5 11
# LIST [7, 3, 6, 6, -1, 3]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=8, buffer=5, rounds=11, numbers=[7, 3, 6, 6, -1, 3]
