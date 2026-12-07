# -*- coding: utf-8 -*-
# תרגיל 11 | רשימות | קריאה ועדכון של תאים קודמים
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי i, v, carry, numbers בכל איטרציה.

numbers = [5, 2, 7, 4, 3]
carry = 1
for i in range(1, len(numbers)):
    v = numbers[i - 1] + numbers[i]
    if v % 2 == 0:
        numbers[i] += carry
        if numbers[i] > 6:
            carry += 2
    else:
        numbers[i - 1] -= 1
        carry += v % 3
    if numbers[i] < carry:
        numbers[i] = carry - numbers[i]
    else:
        carry -= 1
    print(i, v, carry, numbers)
print("FINAL", carry, numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 7 1 [4, 2, 7, 4, 3]
# 2 9 0 [4, 1, 7, 4, 3]
# 3 11 1 [4, 1, 6, 4, 3]
# 4 7 1 [4, 1, 6, 3, 3]
# FINAL 1 [4, 1, 6, 3, 3]
# <<< END EXPECTED OUTPUT
