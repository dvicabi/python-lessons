ids = [4, 2, 4, 4, 3, 2]
values = [10, 20, 30, 40, 50, 60]
result_ids = []
result_values = []
for index in range(len(ids)):
    later = False
    for other in range(index + 1, len(ids)):
        if ids[other] == ids[index]:
            later = True
    if not later:
        result_ids.append(ids[index])
        result_values.append(values[index])
print(result_ids)
print(result_values)
