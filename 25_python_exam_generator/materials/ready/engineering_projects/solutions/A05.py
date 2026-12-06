installed = [2, 4, 1]
versions = [[2, 4, 1], [3, 0, 0], [2, 10, 0], [2, 4, 9], [2, 10, 0], [2, 20, 0]]
enabled = [True, True, True, True, True, False]
best_index = -1
for index in range(len(versions)):
    version = versions[index]
    if enabled[index] and version[0] == installed[0]:
        newer = version[1] > installed[1] or (version[1] == installed[1] and version[2] > installed[2])
        if newer:
            if best_index == -1:
                best_index = index
            else:
                best = versions[best_index]
                if version[1] > best[1] or (version[1] == best[1] and version[2] > best[2]):
                    best_index = index
print(best_index)
