released = [True, False, False, False, False]
deps = [[], [0], [1], [0], [3]]
times = [0, 4, 3, 2, 2]
risks = [0, 2, 2, 1, 1]
priority = [0, 9, 10, 8, 7]
tests_ok = [True, True, True, True, False]
time_budget = 6
risk_budget = 3

# TEAM_CODE
# 01 intake
eligible = []
for i in range(len(released)):
    if not released[i] and times[i] > 0 and risks[i] >= 0 and priority[i] >= 0:
        eligible.append(i)

# 02 testing
tested = []
failed = []
for i in eligible:
    if tests_ok[i]:
        tested.append(i)
    else:
        failed.append(i)

# 03 dependencies
order = []
for turn in range(len(tested)):
    best = -1
    for i in tested:
        if i not in order:
            ready = True
            for d in deps[i]:
                if not released[d] and d not in order:
                    ready = False
            if ready and (best == -1 or priority[i] > priority[best]):
                best = i
    if best != -1:
        order.append(best)
unresolved = []
for i in tested:
    if i not in order:
        unresolved.append(i)

# 04 planning
selected = []
deferred = []
time_plan = time_budget
risk_plan = risk_budget
for i in order:
    ready = True
    for d in deps[i]:
        if not released[d] and d not in selected:
            ready = False
    if ready and times[i] <= time_plan and risks[i] <= risk_plan:
        selected.append(i)
        time_plan -= times[i]
        risk_plan -= risks[i]
    else:
        deferred.append(i)

# 05 audit
audit_ok = True
seen = []
spent_time = 0
spent_risk = 0
for i in selected:
    if i not in tested or i in seen:
        audit_ok = False
    else:
        for d in deps[i]:
            if not released[d] and d not in seen:
                audit_ok = False
        seen.append(i)
        spent_time += times[i]
        spent_risk += risks[i]
if spent_time > time_budget or time_budget - spent_time != time_plan:
    audit_ok = False
if spent_risk > risk_budget or risk_budget - spent_risk != risk_plan:
    audit_ok = False

# 06 commit
released_after = []
for flag in released:
    released_after.append(flag)
time_after = time_budget
risk_after = risk_budget
result = "AUDIT"
if audit_ok:
    result = "OK"
    for i in selected:
        released_after[i] = True
    time_after = time_plan
    risk_after = risk_plan

# FINAL_REPORT
print("result:", result)
print("order:", order)
print("unresolved:", unresolved)
print("selected:", selected)
print("deferred:", deferred)
print("released_after:", released_after)
print("time_after:", time_after)
print("risk_after:", risk_after)
