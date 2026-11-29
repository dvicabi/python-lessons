ids = [101, 102, 103, 104, 105]
types = [1, 2, 1, 1, 2]
severity = [2, 3, 3, 1, 2]
age = [5, 0, 4, 20, 1]
duration = [4, 6, 5, 3, 2]
open_flags = [True, True, True, True, True]
skills = [1, 2, 1]
free = [7, 6, 4]

# TEAM_CODE
# 01 intake
eligible = []
invalid = []
for i in range(len(ids)):
    if open_flags[i]:
        if severity[i] >= 1 and severity[i] <= 3 and age[i] >= 0 and duration[i] > 0 and types[i] > 0:
            eligible.append(i)
        else:
            invalid.append(i)

# 02 priority
scores = []
for value in ids:
    scores.append(-1)
for i in eligible:
    scores[i] = severity[i] * 10 + age[i]
ranking = []
for turn in range(len(eligible)):
    best = -1
    for i in eligible:
        if i not in ranking and (best == -1 or scores[i] > scores[best]):
            best = i
    ranking.append(best)

# 03 skills
candidates = []
for i in range(len(ids)):
    row = []
    if i in eligible:
        for j in range(len(skills)):
            if skills[j] == types[i]:
                row.append(j)
    candidates.append(row)

# 04 allocation
proposed_free = []
for value in free:
    proposed_free.append(value)
assignments = []
waiting = []
for i in ranking:
    best = -1
    for j in candidates[i]:
        if proposed_free[j] >= duration[i] and (best == -1 or proposed_free[j] < proposed_free[best]):
            best = j
    if best == -1:
        waiting.append(i)
    else:
        proposed_free[best] -= duration[i]
        assignments.append([i, best])

# 05 audit
audit_ok = True
seen = []
spent = []
for value in free:
    spent.append(0)
for pair in assignments:
    i = pair[0]
    j = pair[1]
    if i not in ranking or i in seen:
        audit_ok = False
    else:
        allowed = candidates[i]
        if j not in allowed:
            audit_ok = False
        else:
            seen.append(i)
            spent[j] += duration[i]
for i in waiting:
    if i not in ranking or i in seen:
        audit_ok = False
    else:
        seen.append(i)
if len(seen) != len(ranking):
    audit_ok = False
for j in range(len(free)):
    if spent[j] > free[j] or free[j] - spent[j] != proposed_free[j]:
        audit_ok = False

# 06 commit
open_after = []
free_after = []
for flag in open_flags:
    open_after.append(flag)
for value in free:
    free_after.append(value)
closed = 0
result = "AUDIT"
if audit_ok:
    result = "OK"
    for pair in assignments:
        open_after[pair[0]] = False
        closed += 1
    for j in range(len(free)):
        free_after[j] = proposed_free[j]

# FINAL_REPORT
print("result:", result)
print("ranking:", ranking)
print("assignments:", assignments)
print("waiting:", waiting)
print("open_after:", open_after)
print("free_after:", free_after)
print("closed:", closed)
