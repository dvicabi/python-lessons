jobs = [[21, 4, 1, 1], [22, 5, 0, 0], [23, 3, 1, 0], [24, 2, 0, 1]]
used = []
paper = 9
color_cap = [False, True, True]
rate = [1, 2, 1]
time_free = [10, 14, 8]
ink = [10, 12, 10]

# TEAM_CODE
# 1. חוקיות
valid = []
for row in jobs:
    valid.append(row[0] > 0 and row[1] > 0 and (row[2] == 0 or row[2] == 1) and (row[3] == 0 or row[3] == 1))

# 2. חישוב דרישות
sheets = []
ink_need = []
for i in range(len(jobs)):
    row = jobs[i]
    count = 0
    amount = 0
    if valid[i]:
        count = row[1]
        if row[3] == 1:
            rounded = count + 1
            count = rounded // 2
        amount = row[1] * (1 + row[2])
    sheets.append(count)
    ink_need.append(amount)

# 3. התאמת מדפסות
candidates = []
for i in range(len(jobs)):
    row = jobs[i]
    options = []
    if valid[i]:
        for j in range(len(rate)):
            if row[2] == 0 or color_cap[j]:
                options.append(j)
    candidates.append(options)

# 4. תכנון עבודות
paper_plan = paper
time_plan = []
ink_plan = []
known = []
for value in time_free:
    time_plan.append(value)
for value in ink:
    ink_plan.append(value)
for value in used:
    known.append(value)
statuses = []
assigned = []
for i in range(len(jobs)):
    row = jobs[i]
    best = -1
    best_time = -1
    if not valid[i]:
        status = "INVALID"
    elif row[0] in known:
        status = "DUPLICATE"
    elif sheets[i] > paper_plan:
        status = "PAPER"
    else:
        for j in candidates[i]:
            duration = row[1] * rate[j]
            if duration <= time_plan[j] and ink_need[i] <= ink_plan[j] and (best == -1 or duration < best_time):
                best = j
                best_time = duration
        if best == -1:
            status = "PRINTER"
        else:
            status = "OK"
            paper_plan -= sheets[i]
            time_plan[best] -= best_time
            ink_plan[best] -= ink_need[i]
            known.append(row[0])
    statuses.append(status)
    assigned.append(best)

# 5. ביקורת
audit_ok = True
spent_paper = 0
spent_time = []
spent_ink = []
seen = []
for value in rate:
    spent_time.append(0)
    spent_ink.append(0)
for i in range(len(jobs)):
    j = assigned[i]
    row = jobs[i]
    if statuses[i] == "OK":
        options = candidates[i]
        if j not in options or row[0] in used or row[0] in seen:
            audit_ok = False
        else:
            seen.append(row[0])
            spent_paper += sheets[i]
            spent_time[j] += row[1] * rate[j]
            spent_ink[j] += ink_need[i]
    elif j != -1:
        audit_ok = False
if paper_plan < 0 or paper - spent_paper != paper_plan or len(known) != len(used) + len(seen):
    audit_ok = False
for j in range(len(rate)):
    if time_plan[j] < 0 or ink_plan[j] < 0 or time_free[j] - spent_time[j] != time_plan[j] or ink[j] - spent_ink[j] != ink_plan[j]:
        audit_ok = False

# 6. עדכון
result = "AUDIT"
paper_after = paper
time_after = []
ink_after = []
used_after = []
if audit_ok:
    result = "OK"
    paper_after = paper_plan
    for value in time_plan:
        time_after.append(value)
    for value in ink_plan:
        ink_after.append(value)
    for value in known:
        used_after.append(value)
else:
    for value in time_free:
        time_after.append(value)
    for value in ink:
        ink_after.append(value)
    for value in used:
        used_after.append(value)

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("assigned:", assigned)
print("paper_after:", paper_after)
print("time_after:", time_after)
print("ink_after:", ink_after)
print("used_after:", used_after)
