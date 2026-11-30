pending = [True, True, True]
sizes = [2, 3, 1]
priority = [3, 2, 1]
capacity = [3, 3, 2]
rate = [1, 2, 1]
free = [5, 6, 4]
outputs = [[7, 7, 7], [9, 8, 9], [4, -1, 4]]

# TEAM_CODE
# 1. סינון ודירוג
eligible = []
statuses = []
for i in range(len(pending)):
    status = "SKIP"
    if pending[i]:
        status = "INVALID"
        if sizes[i] > 0 and priority[i] >= 0:
            eligible.append(i)
            status = "WAIT"
    statuses.append(status)
ranking = []
for turn in range(len(eligible)):
    best = -1
    for i in eligible:
        if i not in ranking and (best == -1 or priority[i] > priority[best]):
            best = i
    ranking.append(best)

# 2. התאמה
candidates = []
for i in range(len(pending)):
    pairs = []
    if i in eligible:
        for a in range(len(free)):
            for b in range(len(free)):
                if a < b and capacity[a] >= sizes[i] and capacity[b] >= sizes[i]:
                    pairs.append([a, b])
    candidates.append(pairs)

# 3. תכנון
plan = []
for value in free:
    plan.append(value)
assignments = []
for i in ranking:
    best_a = -1
    best_b = -1
    best_cost = -1
    for pair in candidates[i]:
        a = pair[0]
        b = pair[1]
        time_a = sizes[i] * rate[a]
        time_b = sizes[i] * rate[b]
        total = time_a + time_b
        if time_a <= plan[a] and time_b <= plan[b] and (best_a == -1 or total < best_cost):
            best_a = a
            best_b = b
            best_cost = total
    if best_a != -1:
        assignments.append([i, best_a, best_b])
        plan[best_a] -= sizes[i] * rate[best_a]
        plan[best_b] -= sizes[i] * rate[best_b]

# 4. השוואת תוצאות
for row in assignments:
    i = row[0]
    a = row[1]
    b = row[2]
    result_a = outputs[i][a]
    result_b = outputs[i][b]
    if result_a == -1 or result_b == -1:
        statuses[i] = "FAILED"
    elif result_a != result_b:
        statuses[i] = "MISMATCH"
    else:
        statuses[i] = "DONE"

# 5. ביקורת
audit_ok = True
seen = []
check = []
for value in free:
    check.append(value)
for row in assignments:
    i = row[0]
    a = row[1]
    b = row[2]
    if i not in eligible or i in seen or a >= b or capacity[a] < sizes[i] or capacity[b] < sizes[i]:
        audit_ok = False
    else:
        seen.append(i)
        check[a] -= sizes[i] * rate[a]
        check[b] -= sizes[i] * rate[b]
        if check[a] < 0 or check[b] < 0:
            audit_ok = False
        expected = "DONE"
        if outputs[i][a] == -1 or outputs[i][b] == -1:
            expected = "FAILED"
        elif outputs[i][a] != outputs[i][b]:
            expected = "MISMATCH"
        if statuses[i] != expected:
            audit_ok = False
for j in range(len(free)):
    if plan[j] != check[j]:
        audit_ok = False

# 6. עדכון
result = "AUDIT"
free_after = []
pending_after = []
for flag in pending:
    pending_after.append(flag)
if audit_ok:
    result = "OK"
    for value in plan:
        free_after.append(value)
    for row in assignments:
        if statuses[row[0]] == "DONE":
            pending_after[row[0]] = False
else:
    for value in free:
        free_after.append(value)

# FINAL_REPORT
print("result:", result)
print("assignments:", assignments)
print("statuses:", statuses)
print("free_after:", free_after)
print("pending_after:", pending_after)
