# תרגיל 192 | הפיכת סימן והגבלת סכום
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים energy, load, alerts.
# רשמו גם את הערכים שלהם בסיום התוכנית.

energy = 6
load = 7
alerts = 2
matrix = [[3, 8, 4], [7, 4, 1], [2, 9, 7]]

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        for k in range(1, 4):
            v = matrix[i][j] + k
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
            if (energy + load) % 2 == 0:
                matrix[i][j] += 1
            else:
                matrix[i][j] -= 1
print("FINAL", energy, load, alerts)
print("MATRIX", matrix)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 3 18 4
# MATRIX [[0, 5, 1], [6, 1, 0], [1, 6, 6]]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: energy=3, load=18, alerts=4, matrix=[[0, 5, 1], [6, 1, 0], [1, 6, 6]]
