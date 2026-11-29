completed = [True, False, False, False, False]
prereqs = [[], [0], [0], [1], [1, 2]]
times = [2, 5, 3, 4, 6]
values = [1, 8, 8, 9, 10]
minutes_left = 9
attempt_id = 21
used = [20]
score = 75

# TEAM_CODE
# 01 requests
request_ok = attempt_id > 0 and attempt_id not in used and minutes_left >= 0

# 02 prerequisites
available = []
if request_ok:
    for i in range(len(completed)):
        if not completed[i]:
            ok = True
            for prerequisite in prereqs[i]:
                if not completed[prerequisite]:
                    ok = False
            if ok:
                available.append(i)

# 03 time_budget
feasible = []
for i in available:
    if times[i] <= minutes_left:
        feasible.append(i)

# 04 recommendation
chosen = -1
planned_time = 0
for i in feasible:
    if chosen == -1 or values[i] > values[chosen] or (values[i] == values[chosen] and times[i] < times[chosen]):
        chosen = i
if chosen != -1:
    planned_time = times[chosen]

# 05 assessment
score_ok = chosen != -1 and score >= 0 and score <= 100
passed = score_ok and score >= 70

# 06 commit
completed_after = []
used_after = []
for flag in completed:
    completed_after.append(flag)
for value in used:
    used_after.append(value)
minutes_after = minutes_left
if not request_ok:
    result = "REQUEST"
elif len(available) == 0:
    result = "PREREQ"
elif len(feasible) == 0:
    result = "TIME"
elif not score_ok:
    result = "SCORE"
else:
    minutes_after -= planned_time
    used_after.append(attempt_id)
    if passed:
        completed_after[chosen] = True
        result = "PASS"
    else:
        result = "RETRY"

# FINAL_REPORT
print("result:", result)
print("chosen:", chosen)
print("completed_after:", completed_after)
print("minutes_after:", minutes_after)
print("used_after:", used_after)
