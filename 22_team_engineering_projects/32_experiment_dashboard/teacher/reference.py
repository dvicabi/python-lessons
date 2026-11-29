variants = [10, 20, 30]
impressions = [10, 8, 0]
clicks = [4, 3, 0]
conversions = [2, 1, 0]
costs = [10, 5, 0]
seen = [90]
minimum = 15
rows = [[91, 10, 10, 5, 2, 10], [92, 20, 12, 5, 4, 12], [93, 30, 5, 3, 2, 4], [91, 20, 10, 5, 2, 10], [94, 99, 4, 2, 1, 3], [95, 10, 5, 1, 2, 3]]

# TEAM_CODE
# 1. אימות נתונים
valid = []
for row in rows:
    valid.append(row[0] > 0 and row[2] > 0 and row[3] >= 0 and row[3] <= row[2] and row[4] >= 0 and row[4] <= row[3] and row[5] >= 0)

# 2. מיפוי חלופות
indexes = []
for row in rows:
    found = -1
    for i in range(len(variants)):
        if variants[i] == row[1]:
            found = i
    indexes.append(found)

# 3. קליטת דוחות
known = []
delta = []
for code in seen:
    known.append(code)
for i in range(len(variants)):
    delta.append([0, 0, 0, 0])
statuses = []
for i in range(len(rows)):
    row = rows[i]
    j = indexes[i]
    if not valid[i]:
        status = "INVALID"
    elif j == -1:
        status = "UNKNOWN"
    elif row[0] in known:
        status = "DUPLICATE"
    else:
        status = "OK"
        known.append(row[0])
        for k in range(4):
            delta[j][k] += row[k + 2]
    statuses.append(status)

# 4. צבירה וביקורת
impressions_plan = []
clicks_plan = []
conversions_plan = []
costs_plan = []
audit_ok = True
check = []
accepted = []
for i in range(len(variants)):
    check.append([0, 0, 0, 0])
for i in range(len(rows)):
    if statuses[i] == "OK":
        row = rows[i]
        code = row[0]
        j = indexes[i]
        if not valid[i] or j == -1 or code in seen or code in accepted:
            audit_ok = False
        else:
            accepted.append(code)
            for k in range(4):
                check[j][k] += row[k + 2]
if len(known) != len(seen) + len(accepted):
    audit_ok = False
for i in range(len(accepted)):
    if known[len(seen) + i] != accepted[i]:
        audit_ok = False
for i in range(len(variants)):
    for k in range(4):
        if delta[i][k] != check[i][k]:
            audit_ok = False
    imp = impressions[i] + delta[i][0]
    clk = clicks[i] + delta[i][1]
    conv = conversions[i] + delta[i][2]
    money = costs[i] + delta[i][3]
    if imp < 0 or clk < 0 or conv < 0 or clk > imp or conv > clk or money < 0:
        audit_ok = False
    impressions_plan.append(imp)
    clicks_plan.append(clk)
    conversions_plan.append(conv)
    costs_plan.append(money)

# 5. מדדים ובחירה
rates = []
unit_cost = []
selected = -1
for i in range(len(variants)):
    rate_value = -1
    cost_value = -1
    if impressions_plan[i] >= minimum and conversions_plan[i] > 0 and audit_ok:
        numerator = conversions_plan[i] * 1000
        denominator = impressions_plan[i]
        rate_value = numerator // denominator
        numerator = costs_plan[i] * 100
        denominator = conversions_plan[i]
        cost_value = numerator // denominator
    rates.append(rate_value)
    unit_cost.append(cost_value)
    if rate_value >= 0:
        if selected == -1 or rate_value > rates[selected] or (rate_value == rates[selected] and cost_value < unit_cost[selected]):
            selected = i

# 6. התחייבות ודוח
result = "AUDIT"
impressions_after = []
clicks_after = []
conversions_after = []
costs_after = []
seen_after = []
if audit_ok:
    result = "OK"
    for i in range(len(variants)):
        impressions_after.append(impressions_plan[i])
        clicks_after.append(clicks_plan[i])
        conversions_after.append(conversions_plan[i])
        costs_after.append(costs_plan[i])
    for code in known:
        seen_after.append(code)
else:
    for i in range(len(variants)):
        impressions_after.append(impressions[i])
        clicks_after.append(clicks[i])
        conversions_after.append(conversions[i])
        costs_after.append(costs[i])
    for code in seen:
        seen_after.append(code)

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("selected:", selected)
print("rates:", rates)
print("impressions_after:", impressions_after)
print("clicks_after:", clicks_after)
print("conversions_after:", conversions_after)
print("costs_after:", costs_after)
print("seen_after:", seen_after)
