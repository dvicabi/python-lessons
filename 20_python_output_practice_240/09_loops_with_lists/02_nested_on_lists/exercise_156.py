# תרגיל 156 | תנאי מקונן בשלוש רמות
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, buffer, rounds.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 6
buffer = 5
rounds = 0
numbers = [6, 2, 9, 9]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (total + rounds) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, total, buffer, rounds)
print("FINAL", total, buffer, rounds)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 21 9 2
# 1 37 12 4
# 2 51 14 4
# 3 51 14 4
# FINAL 51 14 4
# LIST [6, 3, 11, 6]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=51, buffer=14, rounds=4, numbers=[6, 3, 11, 6]
