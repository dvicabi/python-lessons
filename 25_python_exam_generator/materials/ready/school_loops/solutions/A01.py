energy = 11
cycle = 0
while energy >= 4 and cycle < 5:
    cycle = cycle + 1
    energy = energy - 4
    if cycle % 2 == 0:
        energy = energy + 3
    print(cycle, energy)
print("STOP", cycle, energy)
