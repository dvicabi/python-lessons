start_a = 1
end_a = 4
start_b = 3
end_b = 7
left = start_a
if start_b > left:
    left = start_b
right = end_a
if end_b < right:
    right = end_b
overlap = 0
if right > left:
    overlap = right - left
print(overlap)
