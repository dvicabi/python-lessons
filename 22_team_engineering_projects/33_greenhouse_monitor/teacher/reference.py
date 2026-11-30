last_time = [0, 0, -1]
moisture = [40, 40, 0]
temp = [30, 30, 0]
readings = [[0, 2, 20, 40], [1, 3, 25, 30], [0, 1, 50, 10], [2, 4, 101, 20]]
water = 3
power = 4

# TEAM_CODE
# 1. אימות
valid = []
for row in readings:
    zone = row[0]
    valid.append(zone >= 0 and zone < len(last_time) and row[1] >= 0 and row[2] >= 0 and row[2] <= 100 and row[3] >= 0 and row[3] <= 50)

# 2. קליטת מדידות
time_plan = []
moisture_plan = []
temp_plan = []
for i in range(len(last_time)):
    time_plan.append(last_time[i])
    moisture_plan.append(moisture[i])
    temp_plan.append(temp[i])
reading_status = []
for i in range(len(readings)):
    row = readings[i]
    zone = row[0]
    if not valid[i]:
        reading_status.append("INVALID")
    elif row[1] <= time_plan[zone]:
        reading_status.append("OLD")
    else:
        reading_status.append("ACCEPT")
        time_plan[zone] = row[1]
        moisture_plan[zone] = row[2]
        temp_plan[zone] = row[3]

# 3. דרישות טיפול
water_need = []
power_need = []
for i in range(len(last_time)):
    w = 0
    e = 0
    if time_plan[i] >= 0:
        if moisture_plan[i] < 30:
            w = 2
            e += 1
        if temp_plan[i] > 35:
            e += 2
    water_need.append(w)
    power_need.append(e)

# 4. הקצאה
water_plan = water
power_plan = power
actions = []
for i in range(len(last_time)):
    if time_plan[i] == -1:
        status = "NO_DATA"
    elif water_need[i] == 0 and power_need[i] == 0:
        status = "IDLE"
    elif water_need[i] > water_plan:
        status = "WATER"
    elif power_need[i] > power_plan:
        status = "POWER"
    else:
        status = "OK"
        water_plan -= water_need[i]
        power_plan -= power_need[i]
    actions.append(status)

# 5. ביקורת
check_water = water
check_power = power
audit_ok = True
for i in range(len(actions)):
    if actions[i] == "OK":
        if time_plan[i] == -1:
            audit_ok = False
        if moisture_plan[i] < 30:
            check_water -= 2
            check_power -= 1
        if temp_plan[i] > 35:
            check_power -= 2
        if check_water < 0 or check_power < 0:
            audit_ok = False
if check_water != water_plan or check_power != power_plan:
    audit_ok = False

# 6. התחייבות
result = "AUDIT"
last_after = []
moisture_after = []
temp_after = []
water_after = water
power_after = power
if audit_ok:
    result = "OK"
    water_after = water_plan
    power_after = power_plan
    for i in range(len(last_time)):
        last_after.append(time_plan[i])
        moisture_after.append(moisture_plan[i])
        temp_after.append(temp_plan[i])
else:
    for i in range(len(last_time)):
        last_after.append(last_time[i])
        moisture_after.append(moisture[i])
        temp_after.append(temp[i])

# FINAL_REPORT
print("result:", result)
print("reading_status:", reading_status)
print("actions:", actions)
print("last_after:", last_after)
print("moisture_after:", moisture_after)
print("temp_after:", temp_after)
print("water_after:", water_after)
print("power_after:", power_after)
