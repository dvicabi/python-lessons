def approved_amount(requested, remaining):
    if requested < 0 or remaining < 0:
        return 0
    if requested <= remaining:
        return requested
    return remaining

result = approved_amount(12, 15)
print(result)
