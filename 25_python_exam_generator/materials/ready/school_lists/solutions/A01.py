queue = [4, 0, 0, 7, 0, 2]
index = 0
while index < len(queue):
    if queue[index] == 0:
        queue.pop(index)
    else:
        index = index + 1
queue.insert(1, 9)
print(queue)
print(index)
