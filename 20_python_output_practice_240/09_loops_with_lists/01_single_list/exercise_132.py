# תרגיל 132 | הפיכת סימן והגבלת סכום
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים energy, load, alerts.
# רשמו גם את הערכים שלהם בסיום התוכנית.

energy = 7
load = 4
alerts = 2
numbers = [2, 7, 5, 5, 7, 2]

i = 0
while i < len(numbers):
    v = numbers[i]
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
    if load > alerts:
        numbers[i] = v + 2
    else:
        numbers[i] = v - 2
    i += 1
print("FINAL", energy, load, alerts)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 0 4 4
# LIST [4, 9, 7, 7, 9, 0]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: energy=0, load=4, alerts=4, numbers=[4, 9, 7, 7, 9, 0]
