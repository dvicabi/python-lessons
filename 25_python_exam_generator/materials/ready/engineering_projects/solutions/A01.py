measurements = [82, 85, 69, -1, 68, 67, 83, 84]
alarm = False
high_count = 0
low_count = 0
invalid_count = 0
changes = []
for index in range(len(measurements)):
    value = measurements[index]
    if value < 0 or value > 100:
        high_count = 0
        low_count = 0
        invalid_count = invalid_count + 1
    else:
        if alarm:
            if value <= 70:
                low_count = low_count + 1
            else:
                low_count = 0
            if low_count == 2:
                alarm = False
                low_count = 0
                changes.append([index, "OFF"])
        else:
            if value >= 80:
                high_count = high_count + 1
            else:
                high_count = 0
            if high_count == 2:
                alarm = True
                high_count = 0
                changes.append([index, "ON"])
    print(index, alarm, high_count, low_count)
print(changes)
print(invalid_count)
