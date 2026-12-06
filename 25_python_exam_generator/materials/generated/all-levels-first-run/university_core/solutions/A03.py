def combine_stock(current, incoming):
    result = current.copy()
    for product in incoming:
        if product in result:
            result[product] = result[product] + incoming[product]
        else:
            result[product] = incoming[product]
    return result

current = {'pens': 6, 'pads': 4}
incoming = {'pens': 2, 'clips': 6}
result = combine_stock(current, incoming)
print(result)
