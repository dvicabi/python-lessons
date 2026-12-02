# תרגיל 24 | הפיכת סימן והגבלת סכום
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים energy, load, alerts.
# רשמו גם את הערכים שלהם בסיום התוכנית.

energy = 3
load = 8
alerts = 2

for i in range(1, 4):
    for j in range(1, 3):
        for k in range(1, j + 2):
            v = i + j + k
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
print("FINAL", energy, load, alerts)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 6 10 6
# <<< END EXPECTED OUTPUT
# ערכים סופיים: energy=6, load=10, alerts=6
