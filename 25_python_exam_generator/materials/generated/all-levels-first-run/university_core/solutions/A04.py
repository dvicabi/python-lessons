def read_nonnegative(text, fallback):
    try:
        value = int(text)
    except ValueError:
        return fallback
    if value < 0:
        return fallback
    return value

result = read_nonnegative('3.5', 22)
print(result)
