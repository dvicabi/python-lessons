# תרגיל 122 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 4
right = 4
moves = 1
numbers = [8, 4, 2, 2, 4, 8]

i = 0
while i < len(numbers):
    v = numbers[i]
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
    if right > moves:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    print(i, left, right, moves)
    i += 1
print("FINAL", left, right, moves)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 4 12 0
# 1 8 12 -1
# 2 10 12 -2
# 3 11 10 -1
# 4 11 14 -2
# 5 18 14 -1
# FINAL 18 14 -1
# LIST [10, 6, 4, 4, 6, 10]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=18, right=14, moves=-1, numbers=[10, 6, 4, 4, 6, 10]
