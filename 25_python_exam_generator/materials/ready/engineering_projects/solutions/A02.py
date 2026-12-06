available = [5, 4, 7]
resource_ids = [0, 1, 0]
quantities = [3, 2, 3]
needed = [0] * len(available)
committed = True
for index in range(len(resource_ids)):
    resource = resource_ids[index]
    quantity = quantities[index]
    if resource < 0 or resource >= len(available) or quantity <= 0:
        committed = False
    else:
        needed[resource] = needed[resource] + quantity
for resource in range(len(available)):
    if needed[resource] > available[resource]:
        committed = False
if committed:
    for resource in range(len(available)):
        available[resource] = available[resource] - needed[resource]
print(committed)
print(available)
