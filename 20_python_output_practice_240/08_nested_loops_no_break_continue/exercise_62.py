# תרגיל 62 | הפיכת סימן והגבלת סכום
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים energy, load, alerts.
# רשמו גם את הערכים שלהם בסיום התוכנית.

energy = 5
load = 3
alerts = 2

i = 1
while i <= 3:
    j = 1
    while j <= 2:
        for k in range(1, j + 2):
            v = i * j + k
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
        j += 1
    i += 1
print("FINAL", energy, load, alerts)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 8 5 16
# <<< END EXPECTED OUTPUT
# ערכים סופיים: energy=8, load=5, alerts=16
