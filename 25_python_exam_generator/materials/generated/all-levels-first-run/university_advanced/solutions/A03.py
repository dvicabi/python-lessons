def shortest_route_count(graph, start, target):
    distance = {start: 0}
    ways = {start: 1}
    queue = [start]
    head = 0
    while head < len(queue):
        current = queue[head]
        head = head + 1
        for neighbor in graph[current]:
            next_distance = distance[current] + 1
            if neighbor not in distance:
                distance[neighbor] = next_distance
                ways[neighbor] = ways[current]
                queue.append(neighbor)
            elif distance[neighbor] == next_distance:
                ways[neighbor] = ways[neighbor] + ways[current]
    if target not in ways:
        return 0
    return ways[target]

graph = {'hub1': ['hub2', 'hub3'], 'hub2': ['hub4'], 'hub3': ['hub4'], 'hub4': ['hub5'], 'hub5': []}
result = shortest_route_count(graph, 'hub1', 'hub5')
print(result)
