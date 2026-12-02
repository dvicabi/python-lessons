# תרגיל 52 | העברה בין שני מונים
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים left, right, moves.
# רשמו גם את הערכים שלהם בסיום התוכנית.

left = 2
right = 3
moves = 1

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
        j += 1
    print(i, left, right, moves)
    i += 1
print("FINAL", left, right, moves)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 11 8 -2
# 2 22 21 -2
# 3 33 39 -3
# FINAL 33 39 -3
# <<< END EXPECTED OUTPUT
# ערכים סופיים: left=33, right=39, moves=-3
