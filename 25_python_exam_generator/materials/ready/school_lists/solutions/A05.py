values = [3, 3, 1, 3, 3, 3, 2]
compressed = []
lengths = []
for value in values:
    if len(compressed) == 0 or value != compressed[-1]:
        compressed.append(value)
        lengths.append(1)
    else:
        lengths[-1] = lengths[-1] + 1
print(compressed)
print(lengths)
