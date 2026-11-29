sizes = [3, 1, 2, 2]
occupied = [0, 0, 80, 0]
used = [80]
requests = [[81, 1], [82, 2], [83, 3], [84, 1], [81, 1], [85, 4]]

# TEAM_CODE
# 1. אימות
valid = []
for row in requests:
    valid.append(row[0] > 0 and row[1] >= 1 and row[1] <= 3)

# 2. התאמה פיזית
candidates = []
for i in range(len(requests)):
    choices = []
    if valid[i]:
        for j in range(len(sizes)):
            if sizes[j] >= requests[i][1] and occupied[j] == 0:
                choices.append(j)
    candidates.append(choices)

# 3. תכנון הקצאה
plan = []
known = []
for value in occupied:
    plan.append(value)
for value in used:
    known.append(value)
statuses = []
assigned = []
for i in range(len(requests)):
    code = requests[i][0]
    best = -1
    if not valid[i]:
        status = "INVALID"
    elif code in known:
        status = "DUPLICATE"
    else:
        for j in candidates[i]:
            if plan[j] == 0 and (best == -1 or sizes[j] < sizes[best]):
                best = j
        if best == -1:
            status = "FULL"
        else:
            status = "OK"
            plan[best] = code
            known.append(code)
    assigned.append(best)
    statuses.append(status)

# 4. ביקורת התאמה
seen_cells = []
seen_codes = []
audit_ok = True
for i in range(len(requests)):
    j = assigned[i]
    code = requests[i][0]
    if statuses[i] == "OK":
        choices = candidates[i]
        if j not in choices or j in seen_cells or code in used or code in seen_codes:
            audit_ok = False
        else:
            seen_cells.append(j)
            seen_codes.append(code)
            if plan[j] != code:
                audit_ok = False
    elif j != -1:
        audit_ok = False

# 5. ביקורת יומן
for j in range(len(occupied)):
    if j not in seen_cells and plan[j] != occupied[j]:
        audit_ok = False
if len(known) != len(used) + len(seen_codes):
    audit_ok = False
for i in range(len(seen_codes)):
    if known[len(used) + i] != seen_codes[i]:
        audit_ok = False

# 6. עדכון
occupied_after = []
used_after = []
result = "AUDIT"
if audit_ok:
    result = "OK"
    for value in plan:
        occupied_after.append(value)
    for value in known:
        used_after.append(value)
else:
    for value in occupied:
        occupied_after.append(value)
    for value in used:
        used_after.append(value)

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("assigned:", assigned)
print("occupied_after:", occupied_after)
print("used_after:", used_after)
