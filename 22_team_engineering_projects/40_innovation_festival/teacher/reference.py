active = [True, True, True]
sizes = [4, 3, 5]
equipment_need = [2, 2, 3]
values = [8, 7, 10]
speaker = [1, 1, 2]
allowed_slots = [[0, 1], [0], [0, 1]]
caps = [4, 6]
room_free = [[True, True], [True, True]]
room_price = [2, 3]
equipment_free = [3, 3]
budget = 9
speaker_bookings = []

# TEAM_CODE
# 1. סינון
eligible = []
for i in range(len(active)):
    if active[i] and sizes[i] > 0 and equipment_need[i] >= 0 and values[i] >= 0:
        eligible.append(i)

# 2. חלופות
options = []
for i in range(len(active)):
    row = [[-1, -1]]
    if i in eligible:
        for slot in allowed_slots[i]:
            mentor_free = True
            for booking in speaker_bookings:
                if booking[0] == speaker[i] and booking[1] == slot:
                    mentor_free = False
            for r in range(len(caps)):
                if mentor_free and caps[r] >= sizes[i] and room_free[r][slot]:
                    row.append([slot, r])
    options.append(row)

# 3. סריקת צירופים
feasible = []
for a in options[0]:
    for b in options[1]:
        for c in options[2]:
            proposal = [a, b, c]
            equipment_used = [0, 0]
            value_sum = 0
            cost_sum = 0
            count = 0
            ok = True
            for i in range(3):
                slot = proposal[i][0]
                room = proposal[i][1]
                if slot != -1:
                    count += 1
                    value_sum += values[i]
                    cost_sum += room_price[room] + equipment_need[i]
                    equipment_used[slot] += equipment_need[i]
                    for j in range(i):
                        if proposal[j][0] == slot and (proposal[j][1] == room or speaker[j] == speaker[i]):
                            ok = False
            for s in range(len(equipment_free)):
                if equipment_used[s] > equipment_free[s]:
                    ok = False
            if cost_sum > budget:
                ok = False
            if ok:
                feasible.append([proposal, value_sum, count, cost_sum])

# 4. בחירת תוכנית
selected = [[-1, -1], [-1, -1], [-1, -1]]
total_value = 0
total_cost = 0
best_count = 0
for row in feasible:
    value_sum = row[1]
    count = row[2]
    cost_sum = row[3]
    if value_sum > total_value or (value_sum == total_value and count > best_count) or (value_sum == total_value and count == best_count and cost_sum < total_cost):
        selected = row[0]
        total_value = value_sum
        best_count = count
        total_cost = cost_sum

# 5. ביקורת ובניית מצב
audit_ok = True
rooms_plan = []
equipment_plan = []
active_plan = []
speaker_plan = []
for booking in speaker_bookings:
    speaker_plan.append([booking[0], booking[1]])
for line in room_free:
    copy = []
    for flag in line:
        copy.append(flag)
    rooms_plan.append(copy)
for value in equipment_free:
    equipment_plan.append(value)
for flag in active:
    active_plan.append(flag)
cost_check = 0
value_check = 0
for i in range(3):
    slot = selected[i][0]
    room = selected[i][1]
    if slot != -1:
        allowed = allowed_slots[i]
        if i not in eligible or slot not in allowed or room < 0 or room >= len(caps):
            audit_ok = False
        elif not rooms_plan[room][slot] or caps[room] < sizes[i] or equipment_plan[slot] < equipment_need[i]:
            audit_ok = False
        else:
            for booking in speaker_plan:
                if booking[0] == speaker[i] and booking[1] == slot:
                    audit_ok = False
            speaker_plan.append([speaker[i], slot])
            rooms_plan[room][slot] = False
            equipment_plan[slot] -= equipment_need[i]
            cost_check += room_price[room] + equipment_need[i]
            value_check += values[i]
            active_plan[i] = False
if cost_check != total_cost or value_check != total_value or cost_check > budget:
    audit_ok = False

# 6. מסירה
result = "AUDIT"
active_after = []
rooms_after = []
equipment_after = []
speaker_after = []
budget_after = budget
if audit_ok:
    active_after = active_plan
    rooms_after = rooms_plan
    equipment_after = equipment_plan
    speaker_after = speaker_plan
    budget_after -= total_cost
    result = "NONE"
    if best_count > 0:
        result = "OK"
else:
    for booking in speaker_bookings:
        speaker_after.append([booking[0], booking[1]])
    for flag in active:
        active_after.append(flag)
    for line in room_free:
        copy = []
        for flag in line:
            copy.append(flag)
        rooms_after.append(copy)
    for value in equipment_free:
        equipment_after.append(value)

# FINAL_REPORT
print("result:", result)
print("selected:", selected)
print("total_value:", total_value)
print("total_cost:", total_cost)
print("active_after:", active_after)
print("rooms_after:", rooms_after)
print("equipment_after:", equipment_after)
print("budget_after:", budget_after)
print("speaker_after:", speaker_after)
