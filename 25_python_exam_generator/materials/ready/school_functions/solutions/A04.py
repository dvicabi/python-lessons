def first_repeat(values, index):
    if index >= len(values) - 1:
        return -1
    if values[index] == values[index + 1]:
        return index
    return first_repeat(values, index + 1)
