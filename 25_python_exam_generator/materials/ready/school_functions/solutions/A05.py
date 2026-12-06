def prefix_averages(values):
    result = []
    running_total = 0
    for index in range(len(values)):
        running_total = running_total + values[index]
        result.append(running_total / (index + 1))
    return result
