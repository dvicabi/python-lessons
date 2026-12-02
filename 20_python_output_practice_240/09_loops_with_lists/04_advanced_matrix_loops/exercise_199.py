# תרגיל 199 | שימוש בתוצאות מאותה איטרציה
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים total, pending, done.
# רשמו גם את הערכים שלהם בסיום התוכנית.

total = 6
pending = 4
done = 0
matrix = [[8, 4, 9], [3, 9, 6]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 3):
            v = matrix[i][j] + k
            t = k - 1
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
            if (total + pending) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
    print(i, total, pending, done)
print("FINAL", total, pending, done)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 0 12 32 18
# 1 18 52 36
# FINAL 18 52 36
# MATRIX [[10, 6, 9], [3, 9, 8]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: total=18, pending=52, done=36, matrix=[[10, 6, 9], [3, 9, 8]]
