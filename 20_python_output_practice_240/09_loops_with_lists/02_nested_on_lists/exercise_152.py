# תרגיל 152 | הפיכת סימן והגבלת סכום
# מה הפלט המדויק? הכינו טבלת מעקב למשתנים energy, load, alerts.
# רשמו גם את הערכים שלהם בסיום התוכנית.

energy = 2
load = 5
alerts = 2
numbers = [3, 8, 6, 6]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        v = numbers[i] + numbers[j]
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
        if (energy + alerts) % 2 == 0:
            numbers[j] += 1
        else:
            numbers[j] -= 1
print("FINAL", energy, load, alerts)
print("LIST", numbers)

# --------------------------------------
# פתרון סופי:
# >>> EXPECTED OUTPUT
# FINAL 5 6 8
# LIST [3, 7, 4, 3]
# <<< END EXPECTED OUTPUT
# ערכים סופיים: energy=5, load=6, alerts=8, numbers=[3, 7, 4, 3]
