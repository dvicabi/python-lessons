def transfer_first(source, target):
    item = source.pop(0)
    target.append(item)
    return target
first = [2, 4]
second = [7]
returned = transfer_first(first, second)
transfer_first(second, first)
print(first)
print(second)
print(returned)
