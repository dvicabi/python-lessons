def count_routes(n, previous_three):
    if n == 0:
        return 1
    total = count_routes(n - 1, False)
    if n >= 3 and not previous_three:
        total = total + count_routes(n - 3, True)
    return total
