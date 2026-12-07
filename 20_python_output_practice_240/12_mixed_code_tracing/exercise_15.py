# -*- coding: utf-8 -*-
# תרגיל 15 | פונקציות ורשימות | שינוי רשימה מול עותק
# מה הפלט המדויק? חשבו לפני הרצה.
# עקבו אחרי הרשימות בכל קריאה, ולא רק אחרי הערך המוחזר.

def edit(items, n):
    items[0] += n
    copy = items[:]
    if items[0] % 2 == 0:
        items.append(n)
        copy[-1] -= n
    else:
        copy.append(items[0])
    print("IN", items, copy)
    return copy

first = [3, 8, 2]
second = first
third = edit(second, 1)
third = edit(third, 2)
print("FINAL", first, second, third)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# IN [4, 8, 2, 1] [4, 8, 1]
# IN [6, 8, 1, 2] [6, 8, -1]
# FINAL [4, 8, 2, 1] [4, 8, 2, 1] [6, 8, -1]
# <<< END EXPECTED OUTPUT
