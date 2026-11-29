article_ids = [11, 12, 13, 14, 15]
active = [True, True, True, True, True]
approved = [True, False, True, True, True]
category = [0, 1, 0, 1, 1]
lengths = [4, 2, 3, 4, 2]
scores = [8, 10, 8, 7, 6]
space = 7
limits = [1, 2]

# TEAM_CODE
# 01 intake
eligible = []
for i in range(len(article_ids)):
    if active[i] and category[i] >= 0 and category[i] < len(limits) and lengths[i] > 0 and scores[i] >= 0:
        eligible.append(i)

# 02 review
reviewed = []
returned = []
for i in eligible:
    if approved[i]:
        reviewed.append(i)
    else:
        returned.append(i)

# 03 ranking
ranking = []
for turn in range(len(reviewed)):
    best = -1
    for i in reviewed:
        if i not in ranking:
            if best == -1 or scores[i] > scores[best] or (scores[i] == scores[best] and lengths[i] < lengths[best]):
                best = i
    ranking.append(best)

# 04 layout
limits_plan = []
for value in limits:
    limits_plan.append(value)
space_plan = space
selected = []
skipped = []
for i in ranking:
    cat = category[i]
    if lengths[i] <= space_plan and limits_plan[cat] > 0:
        selected.append(i)
        space_plan -= lengths[i]
        limits_plan[cat] -= 1
    else:
        skipped.append(i)

# 05 audit
audit_ok = True
seen = []
used_space = 0
counts = []
for value in limits:
    counts.append(0)
for i in selected:
    if i not in reviewed or i in seen:
        audit_ok = False
    else:
        seen.append(i)
        used_space += lengths[i]
        counts[category[i]] += 1
if used_space > space or space - used_space != space_plan:
    audit_ok = False
for j in range(len(limits)):
    if counts[j] > limits[j] or limits[j] - counts[j] != limits_plan[j]:
        audit_ok = False

# 06 publish
active_after = []
limits_after = []
for flag in active:
    active_after.append(flag)
for value in limits:
    limits_after.append(value)
space_after = space
result = "AUDIT"
if audit_ok:
    result = "OK"
    for i in selected:
        active_after[i] = False
    space_after = space_plan
    for j in range(len(limits)):
        limits_after[j] = limits_plan[j]

# FINAL_REPORT
print("result:", result)
print("ranking:", ranking)
print("selected:", selected)
print("skipped:", skipped)
print("active_after:", active_after)
print("space_after:", space_after)
print("limits_after:", limits_after)
