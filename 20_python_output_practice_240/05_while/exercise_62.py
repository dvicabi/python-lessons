# תרגיל 62 | הפיכת סימן והגבלת סכום
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים energy, load, alerts.
# רשמו גם את הערכים שלהם בסיום התוכנית.

energy = 6
load = 6
alerts = 2

i = 2
while i <= 9:
    v = i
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
        i += 1
    else:
        i += 3
print("FINAL", energy, load, alerts)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 3 5 2
# <<< END EXPECTED OUTPUT
# ערכים סופיים: energy=3, load=5, alerts=2
