text = input()
index = 0
depth = 0
peak = 0
valid = True
while index < len(text):
    if text[index] == "(":
        depth = depth + 1
        if depth > peak:
            peak = depth
    else:
        depth = depth - 1
        if depth < 0:
            valid = False
    index = index + 1
if valid and depth == 0:
    print("VALID")
    print(peak)
else:
    print("INVALID")
