pending = [True, True, True, True]
subject = [1, 1, 2, 1]
priority = [3, 2, 4, 1]
learner_slots = [[0, 1], [0], [1, 0], [0, 1]]
mentor_subject = [1, 1, 2]
mentor_slots = [[True, True], [True, False], [False, True]]
quota = [2, 1, 1]

# TEAM_CODE
# 1. סינון
eligible = []
for i in range(len(pending)):
    if pending[i] and subject[i] > 0 and priority[i] >= 0 and len(learner_slots[i]) > 0:
        eligible.append(i)

# 2. דירוג
ranking = []
for turn in range(len(eligible)):
    best = -1
    for i in eligible:
        if i not in ranking and (best == -1 or priority[i] > priority[best]):
            best = i
    ranking.append(best)

# 3. מועמדים
candidates = []
for i in range(len(pending)):
    options = []
    for slot in learner_slots[i]:
        for j in range(len(quota)):
            if subject[i] == mentor_subject[j] and mentor_slots[j][slot] and quota[j] > 0:
                options.append([slot, j])
    candidates.append(options)

# 4. תכנון
slots_plan = []
quota_plan = []
for j in range(len(quota)):
    line = []
    for flag in mentor_slots[j]:
        line.append(flag)
    slots_plan.append(line)
    quota_plan.append(quota[j])
matches = []
waiting = []
for i in ranking:
    best_slot = -1
    best_mentor = -1
    for option in candidates[i]:
        slot = option[0]
        j = option[1]
        if quota_plan[j] > 0 and slots_plan[j][slot]:
            if best_mentor == -1:
                best_slot = slot
                best_mentor = j
            elif slot == best_slot and quota_plan[j] > quota_plan[best_mentor]:
                best_mentor = j
    if best_mentor == -1:
        waiting.append(i)
    else:
        matches.append([i, best_mentor, best_slot])
        quota_plan[best_mentor] -= 1
        slots_plan[best_mentor][best_slot] = False

# 5. ביקורת
audit_ok = True
seen = []
quota_check = []
slots_check = []
for j in range(len(quota)):
    quota_check.append(quota[j])
    line = []
    for flag in mentor_slots[j]:
        line.append(flag)
    slots_check.append(line)
for row in matches:
    i = row[0]
    j = row[1]
    slot = row[2]
    allowed = learner_slots[i]
    if i not in eligible or i in seen or slot not in allowed or mentor_subject[j] != subject[i] or not slots_check[j][slot] or quota_check[j] <= 0:
        audit_ok = False
    else:
        seen.append(i)
        slots_check[j][slot] = False
        quota_check[j] -= 1
for j in range(len(quota)):
    if quota_check[j] != quota_plan[j]:
        audit_ok = False
    for slot in range(len(slots_check[j])):
        if slots_check[j][slot] != slots_plan[j][slot]:
            audit_ok = False
for i in waiting:
    if i in seen or i not in eligible:
        audit_ok = False
    else:
        seen.append(i)
if len(seen) != len(eligible):
    audit_ok = False

# 6. עדכון
result = "AUDIT"
pending_after = []
slots_after = []
quota_after = []
for flag in pending:
    pending_after.append(flag)
if audit_ok:
    result = "OK"
    for row in matches:
        pending_after[row[0]] = False
    slots_after = slots_plan
    quota_after = quota_plan
else:
    for j in range(len(quota)):
        line = []
        for flag in mentor_slots[j]:
            line.append(flag)
        slots_after.append(line)
        quota_after.append(quota[j])

# FINAL_REPORT
print("result:", result)
print("matches:", matches)
print("waiting:", waiting)
print("pending_after:", pending_after)
print("slots_after:", slots_after)
print("quota_after:", quota_after)
