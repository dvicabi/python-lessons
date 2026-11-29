enabled = [True, True, True, True]
done = [False, False, False, False]
base_cost = [3, 3, 4, 2]
surcharge = [1, 0, 1, 0]
hours = [3, 2, 4, 2]
benefits = [8, 7, 12, 4]
prereqs = [[], [0], [], []]
conflicts = [[2, 3]]
budget = 8
time_budget = 6

# TEAM_CODE
# 01 intake
eligible = []
for i in range(4):
    if enabled[i] and not done[i] and base_cost[i] > 0 and surcharge[i] >= 0 and hours[i] > 0 and benefits[i] >= 0:
        eligible.append(i)

# 02 costing
costs = [-1, -1, -1, -1]
for i in eligible:
    costs[i] = base_cost[i] + surcharge[i]

# 03 constraints
combinations = []
for a in range(2):
    for b in range(2):
        for c in range(2):
            for d in range(2):
                flags = [a, b, c, d]
                chosen = []
                ok = True
                for i in range(4):
                    if flags[i] == 1:
                        chosen.append(i)
                        if i not in eligible:
                            ok = False
                for i in chosen:
                    for prerequisite in prereqs[i]:
                        if not done[prerequisite] and prerequisite not in chosen:
                            ok = False
                for pair in conflicts:
                    x = pair[0]
                    y = pair[1]
                    if (x in chosen and (y in chosen or done[y])) or (y in chosen and done[x]):
                        ok = False
                if ok:
                    combinations.append(chosen)

# 04 metrics
options = []
for group in combinations:
    cost = 0
    effort = 0
    value = 0
    for i in group:
        cost += costs[i]
        effort += hours[i]
        value += benefits[i]
    options.append([group, cost, effort, value])

# 05 selection
selected = []
chosen_cost = 0
chosen_hours = 0
chosen_value = 0
for option in options:
    group = option[0]
    cost = option[1]
    effort = option[2]
    value = option[3]
    if cost <= budget and effort <= time_budget:
        if value > chosen_value or (value == chosen_value and cost < chosen_cost) or (value == chosen_value and cost == chosen_cost and effort < chosen_hours):
            selected = group
            chosen_cost = cost
            chosen_hours = effort
            chosen_value = value

# 06 commit
audit_ok = True
found = False
for group in combinations:
    if len(group) == len(selected):
        same = True
        for j in range(len(group)):
            if group[j] != selected[j]:
                same = False
        if same:
            found = True
seen = []
check_cost = 0
check_hours = 0
check_value = 0
for i in selected:
    if i not in eligible or i in seen:
        audit_ok = False
    else:
        seen.append(i)
        check_cost += costs[i]
        check_hours += hours[i]
        check_value += benefits[i]
if not found or check_cost != chosen_cost or check_hours != chosen_hours or check_value != chosen_value or check_cost > budget or check_hours > time_budget:
    audit_ok = False
done_after = []
for flag in done:
    done_after.append(flag)
budget_after = budget
time_after = time_budget
result = "AUDIT"
if audit_ok:
    result = "NONE"
    if len(selected) > 0:
        result = "OK"
        for i in selected:
            done_after[i] = True
        budget_after -= chosen_cost
        time_after -= chosen_hours

# FINAL_REPORT
print("result:", result)
print("selected:", selected)
print("chosen_cost:", chosen_cost)
print("chosen_hours:", chosen_hours)
print("chosen_value:", chosen_value)
print("done_after:", done_after)
print("budget_after:", budget_after)
print("time_after:", time_after)
