expected = ["X", "Y", "X", "Z"]
scanned = ["X", "X", "W", "Y", "X"]
used = [False] * len(expected)
matches = []
unexpected = []
for scan_index in range(len(scanned)):
    match_index = -1
    expected_index = 0
    while expected_index < len(expected) and match_index == -1:
        if not used[expected_index] and expected[expected_index] == scanned[scan_index]:
            match_index = expected_index
        expected_index = expected_index + 1
    if match_index == -1:
        unexpected.append(scan_index)
    else:
        used[match_index] = True
        matches.append([scan_index, match_index])
missing = []
for expected_index in range(len(expected)):
    if not used[expected_index]:
        missing.append(expected_index)
print(matches)
print(unexpected)
print(missing)
