def longest_alert(readings, threshold):
    longest = 0
    current = 0
    for value in readings:
        if value >= threshold:
            current = current + 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest

readings = [7, 10, 7, 10, 12, 12, 7, 11]
result = longest_alert(readings, 9)
print(result)
