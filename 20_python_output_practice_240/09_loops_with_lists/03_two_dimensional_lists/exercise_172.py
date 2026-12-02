# תרגיל 172 | הפיכת סימן והגבלת סכום
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים energy, load, alerts.
# רשמו גם את הערכים שלהם בסיום התוכנית.

energy = 4
load = 6
alerts = 2
matrix = [[2, 7, 3], [6, 3, 9], [1, 8, 6]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        v = matrix[i][j]
        if (v + load) % 3 == 1:
            energy -= v
            if energy < 0:
                energy = -energy
                alerts += 2
        else:
            energy += 2
        if energy > 10:
            load += energy // 3
            energy = energy % 10
        elif energy <= 3:
            load -= 1
        if load < 0:
            load = 0
        if energy >= load:
            matrix[i][j] = v + alerts % 3
        else:
            matrix[i][j] = v - 1
print("FINAL", energy, load, alerts)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 10 3 6
# MATRIX [[4, 6, 2], [6, 3, 9], [1, 8, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: energy=10, load=3, alerts=6, matrix=[[4, 6, 2], [6, 3, 9], [1, 8, 6]]
