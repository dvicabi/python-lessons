start_a = 3
end_a = 6
start_b = 4
end_b = 8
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
