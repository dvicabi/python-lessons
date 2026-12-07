# -*- coding: utf-8 -*-
# תרגיל 10 | לולאות מקוננות | שלוש לולאות ושינוי סף
# מה הפלט המדויק? חשבו לפני הרצה.
# הכינו טבלת מעקב של i, j, k, total, gate, marks.

total = 2
gate = 3
marks = 0
for i in range(1, 3):
    for j in range(1, 3):
        for k in range(j, j + 2):
            v = i + j * k
            if v % gate == 0:
                total += v
                if total % 2 == 0:
                    marks += k
            else:
                total -= j
            if total >= gate * 2:
                gate += 1
            elif total < 0:
                gate = 2
            if (total + marks) % 3 == 0:
                marks += 1
        print(i, j, total, gate, marks)
print("FINAL", total, gate, marks)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# 1 1 4 3 3
# 1 2 0 3 4
# 2 1 2 3 5
# 2 2 16 5 12
# FINAL 16 5 12
# <<< END EXPECTED OUTPUT
