requirement_count = 6
coverage = [[1, 1, 1, 1, 0, 0], [1, 1, 0, 0, 1, 0], [0, 0, 1, 1, 0, 1], [0, 0, 0, 0, 1, 1]]
durations = [4, 3, 3, 5]
budget = 6
covered = [False] * requirement_count
selected = [False] * len(coverage)
selected_indexes = []
spent = 0
searching = True
while searching:
    best_index = -1
    best_gain = 0
    best_duration = 0
    for index in range(len(coverage)):
        if not selected[index] and spent + durations[index] <= budget:
            gain = 0
            for requirement in range(requirement_count):
                if coverage[index][requirement] == 1 and not covered[requirement]:
                    gain = gain + 1
            if gain > 0:
                if best_index == -1 or gain > best_gain or (gain == best_gain and durations[index] < best_duration):
                    best_index = index
                    best_gain = gain
                    best_duration = durations[index]
    if best_index == -1:
        searching = False
    else:
        selected[best_index] = True
        selected_indexes.append(best_index)
        spent = spent + durations[best_index]
        for requirement in range(requirement_count):
            if coverage[best_index][requirement] == 1:
                covered[requirement] = True
uncovered = []
for requirement in range(requirement_count):
    if not covered[requirement]:
        uncovered.append(requirement)
print(selected_indexes)
print(spent)
print(uncovered)
