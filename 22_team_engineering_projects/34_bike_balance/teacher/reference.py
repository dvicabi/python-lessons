bikes = [5, 1, 0, 4]
target = [2, 3, 2, 2]
caps = [6, 4, 3, 5]
cost = [[0, 2, 4, 3], [2, 0, 2, 4], [4, 2, 0, 1], [3, 4, 1, 0]]
budget = 7
limit = 4

# TEAM_CODE
# 1. מועמדים ראשוניים
donors = []
receivers = []
for i in range(len(bikes)):
    if bikes[i] > target[i]:
        donors.append(i)
    elif bikes[i] < target[i]:
        receivers.append(i)

# 2. מיפוי זוגות
pairs = []
for j in receivers:
    for i in donors:
        pairs.append([i, j, cost[i][j]])

# 3. תכנון מדורג
plan = []
for value in bikes:
    plan.append(value)
left = budget
moves = []
for turn in range(limit):
    best = -1
    best_gap = -1
    best_cost = -1
    for k in range(len(pairs)):
        i = pairs[k][0]
        j = pairs[k][1]
        price = pairs[k][2]
        gap = target[j] - plan[j]
        if plan[i] > target[i] and gap > 0 and plan[j] < caps[j] and price <= left:
            if best == -1 or gap > best_gap or (gap == best_gap and price < best_cost):
                best = k
                best_gap = gap
                best_cost = price
    if best != -1:
        i = pairs[best][0]
        j = pairs[best][1]
        plan[i] -= 1
        plan[j] += 1
        left -= best_cost
        moves.append([i, j, best_cost])

# 4. ביקורת רצף
check = []
for value in bikes:
    check.append(value)
check_left = budget
audit_ok = True
for move in moves:
    i = move[0]
    j = move[1]
    price = move[2]
    if i < 0 or i >= len(bikes) or j < 0 or j >= len(bikes) or i == j:
        audit_ok = False
    elif check[i] <= target[i] or check[j] >= target[j] or check[j] >= caps[j] or price != cost[i][j] or price > check_left:
        audit_ok = False
    else:
        check[i] -= 1
        check[j] += 1
        check_left -= price

# 5. בדיקת מאזן
initial_total = 0
final_total = 0
for i in range(len(bikes)):
    initial_total += bikes[i]
    final_total += plan[i]
    if plan[i] != check[i] or plan[i] < 0 or plan[i] > caps[i]:
        audit_ok = False
if initial_total != final_total or check_left != left or len(moves) > limit:
    audit_ok = False

# 6. עדכון ודוח
result = "AUDIT"
bikes_after = []
budget_after = budget
deficits = []
if audit_ok:
    result = "OK"
    budget_after = left
    for value in plan:
        bikes_after.append(value)
else:
    for value in bikes:
        bikes_after.append(value)
for i in range(len(bikes)):
    gap = target[i] - bikes_after[i]
    if gap < 0:
        gap = 0
    deficits.append(gap)

# FINAL_REPORT
print("result:", result)
print("moves:", moves)
print("bikes_after:", bikes_after)
print("budget_after:", budget_after)
print("deficits:", deficits)
