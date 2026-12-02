# תרגיל 142 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 6
right = 5
moves = 1
numbers = [9, 5, 3, 3]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
        if left < right:
            left += v
            if left % 3 == 0:
                right -= 2
        else:
            right += v
        if left - right >= 2:
            moves += 1
            left -= 1
        elif left == right:
            moves += 2
        else:
            moves -= 1
        if (left + moves) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
    print(i, left, right, moves)
print("FINAL", left, right, moves)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 18 29 -2
# 1 35 27 -2
# 2 34 31 -1
# 3 34 31 -1
# FINAL 34 31 -1
# LIST [9, 6, 1, 2]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=34, right=31, moves=-1, numbers=[9, 6, 1, 2]
