def count_routes(distance):
    if distance == 0:
        return 1
    if distance < 0:
        return 0
    return count_routes(distance - 2) + count_routes(distance - 3)

result = count_routes(6)
print(result)
