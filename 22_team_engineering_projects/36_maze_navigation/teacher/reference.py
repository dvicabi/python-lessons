grid = [[0, 0, 1, 0], [1, 0, 1, 0], [0, 0, 0, 0]]
start = [0, 0]
goal = [0, 3]
budget = 8

# TEAM_CODE
# 1. אימות
height = len(grid)
width = len(grid[0])
valid = True
for point in [start, goal]:
    r = point[0]
    c = point[1]
    if r < 0 or r >= height or c < 0 or c >= width:
        valid = False
    elif grid[r][c] != 0:
        valid = False

# 2. אתחול
dist = []
parent_r = []
parent_c = []
for r in range(height):
    drow = []
    prow = []
    crow = []
    for c in range(width):
        drow.append(-1)
        prow.append(-1)
        crow.append(-1)
    dist.append(drow)
    parent_r.append(prow)
    parent_c.append(crow)
queue = []
head = 0
if valid:
    dist[start[0]][start[1]] = 0
    queue.append([start[0], start[1]])

# 3. חיפוש
dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]
while head < len(queue):
    point = queue[head]
    head += 1
    r = point[0]
    c = point[1]
    for k in range(4):
        nr = r + dr[k]
        nc = c + dc[k]
        if nr >= 0 and nr < height and nc >= 0 and nc < width:
            if grid[nr][nc] == 0 and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                parent_r[nr][nc] = r
                parent_c[nr][nc] = c
                queue.append([nr, nc])

# 4. שחזור מסלול
distance = -1
path = []
if valid:
    distance = dist[goal[0]][goal[1]]
if distance >= 0:
    reverse_path = []
    r = goal[0]
    c = goal[1]
    reverse_path.append([r, c])
    for step in range(distance):
        nr = parent_r[r][c]
        nc = parent_c[r][c]
        r = nr
        c = nc
        reverse_path.append([r, c])
    for i in range(len(reverse_path)):
        path.append(reverse_path[len(reverse_path) - 1 - i])

# 5. ביקורת
audit_ok = True
if distance >= 0:
    if len(path) != distance + 1:
        audit_ok = False
    if path[0][0] != start[0] or path[0][1] != start[1] or path[len(path) - 1][0] != goal[0] or path[len(path) - 1][1] != goal[1]:
        audit_ok = False
    for i in range(len(path)):
        r = path[i][0]
        c = path[i][1]
        if r < 0 or r >= height or c < 0 or c >= width:
            audit_ok = False
        elif grid[r][c] != 0:
            audit_ok = False
        if i > 0:
            d1 = r - path[i - 1][0]
            d2 = c - path[i - 1][1]
            if d1 < 0:
                d1 = -d1
            if d2 < 0:
                d2 = -d2
            if d1 + d2 != 1:
                audit_ok = False

# 6. החלטה
position_after = [start[0], start[1]]
budget_after = budget
if not valid:
    result = "INVALID"
elif distance == -1:
    result = "NO_PATH"
elif not audit_ok:
    result = "AUDIT"
elif distance > budget:
    result = "BUDGET"
else:
    result = "OK"
    position_after = [goal[0], goal[1]]
    budget_after -= distance

# FINAL_REPORT
print("result:", result)
print("path:", path)
print("distance:", distance)
print("position_after:", position_after)
print("budget_after:", budget_after)
