members = [10, 20]
plans = [0, 1]
price = [6, 9]
period = [5, 10]
allowance = [4, 7]
credits = [12, 8]
expires = [5, 9]
remaining = [2, 3]
today = 5
used = [90]
events = [[91, 10, 2, 1], [92, 10, 1, 0], [93, 10, 2, 4], [92, 10, 1, 0], [94, 20, 1, 0], [95, 20, 2, 3], [96, 20, 2, 1]]

# TEAM_CODE
# 1. אימות
valid = []
for row in events:
    valid.append(row[0] > 0 and ((row[2] == 1 and row[3] == 0) or (row[2] == 2 and row[3] > 0)))

# 2. מיפוי
indexes = []
for row in events:
    found = -1
    for i in range(len(members)):
        if members[i] == row[1]:
            found = i
    indexes.append(found)

# 3. כללי מסלולים
fees = []
days = []
units = []
for j in range(len(members)):
    plan_index = plans[j]
    fees.append(price[plan_index])
    days.append(period[plan_index])
    units.append(allowance[plan_index])

# 4. עיבוד רצף
credit_plan = []
expiry_plan = []
quota_plan = []
known = []
for j in range(len(members)):
    credit_plan.append(credits[j])
    expiry_plan.append(expires[j])
    quota_plan.append(remaining[j])
for code in used:
    known.append(code)
statuses = []
charged = 0
consumed = 0
for i in range(len(events)):
    row = events[i]
    code = row[0]
    j = indexes[i]
    if not valid[i]:
        status = "INVALID"
    elif j == -1:
        status = "UNKNOWN"
    elif code in known:
        status = "DUPLICATE"
    elif row[2] == 1:
        if fees[j] > credit_plan[j]:
            status = "FUNDS"
        else:
            status = "RENEWED"
            credit_plan[j] -= fees[j]
            charged += fees[j]
            if expiry_plan[j] < today:
                expiry_plan[j] = today
            expiry_plan[j] += days[j]
            quota_plan[j] = units[j]
            known.append(code)
    elif today >= expiry_plan[j]:
        status = "EXPIRED"
    elif row[3] > quota_plan[j]:
        status = "QUOTA"
    else:
        status = "USED"
        quota_plan[j] -= row[3]
        consumed += row[3]
        known.append(code)
    statuses.append(status)

# 5. ביקורת
audit_ok = True
cc = []
ee = []
qq = []
seen = []
for j in range(len(members)):
    cc.append(credits[j])
    ee.append(expires[j])
    qq.append(remaining[j])
check_charged = 0
check_consumed = 0
for i in range(len(events)):
    row = events[i]
    j = indexes[i]
    code = row[0]
    if statuses[i] == "RENEWED" or statuses[i] == "USED":
        if not valid[i] or j == -1 or code in used or code in seen:
            audit_ok = False
        else:
            seen.append(code)
            if statuses[i] == "RENEWED":
                if row[2] != 1 or cc[j] < fees[j]:
                    audit_ok = False
                cc[j] -= fees[j]
                check_charged += fees[j]
                if ee[j] < today:
                    ee[j] = today
                ee[j] += days[j]
                qq[j] = units[j]
            else:
                if row[2] != 2 or today >= ee[j] or row[3] > qq[j]:
                    audit_ok = False
                qq[j] -= row[3]
                check_consumed += row[3]
for j in range(len(members)):
    if cc[j] != credit_plan[j] or ee[j] != expiry_plan[j] or qq[j] != quota_plan[j]:
        audit_ok = False
if check_charged != charged or check_consumed != consumed or len(known) != len(used) + len(seen):
    audit_ok = False
for i in range(len(seen)):
    if known[len(used) + i] != seen[i]:
        audit_ok = False

# 6. התחייבות
result = "AUDIT"
credits_after = []
expires_after = []
remaining_after = []
used_after = []
if audit_ok:
    result = "OK"
    credits_after = credit_plan
    expires_after = expiry_plan
    remaining_after = quota_plan
    used_after = known
else:
    for j in range(len(members)):
        credits_after.append(credits[j])
        expires_after.append(expires[j])
        remaining_after.append(remaining[j])
    for code in used:
        used_after.append(code)
    charged = 0
    consumed = 0

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("credits_after:", credits_after)
print("expires_after:", expires_after)
print("remaining_after:", remaining_after)
print("used_after:", used_after)
print("charged:", charged)
print("consumed:", consumed)
