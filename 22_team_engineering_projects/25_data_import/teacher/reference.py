accounts = [10, 20]
balances = [8, 4]
used = [90]
rows = [[91, 10, -5], [92, 20, 3], [91, 20, 2], [93, 10, -4], [94, 99, 1], [90, 20, 2], [95, 10, 2]]

# TEAM_CODE
# 1. אימות
valid = []
for row in rows:
    valid.append(row[0] > 0 and row[2] != 0)

# 2. מיפוי
indexes = []
for row in rows:
    found = -1
    for i in range(len(accounts)):
        if accounts[i] == row[1]:
            found = i
    indexes.append(found)

# 3. תכנון
planned = []
known = []
for value in balances:
    planned.append(value)
for value in used:
    known.append(value)
statuses = []
for i in range(len(rows)):
    row = rows[i]
    j = indexes[i]
    if not valid[i]:
        statuses.append("INVALID")
    elif j == -1:
        statuses.append("UNKNOWN")
    elif row[0] in known:
        statuses.append("DUPLICATE")
    elif planned[j] + row[2] < 0:
        statuses.append("FUNDS")
    else:
        statuses.append("OK")
        planned[j] += row[2]
        known.append(row[0])

# 4. סכימה
net = []
seen = []
for value in balances:
    net.append(0)
audit_ok = True
for i in range(len(rows)):
    if statuses[i] == "OK":
        row = rows[i]
        j = indexes[i]
        transaction = row[0]
        if not valid[i] or j == -1 or transaction in used or transaction in seen:
            audit_ok = False
        else:
            net[j] += row[2]
            seen.append(transaction)

# 5. ביקורת
for j in range(len(balances)):
    if balances[j] + net[j] != planned[j] or planned[j] < 0:
        audit_ok = False
if len(known) != len(used) + len(seen):
    audit_ok = False
for i in range(len(seen)):
    if known[len(used) + i] != seen[i]:
        audit_ok = False

# 6. עדכון
balances_after = []
used_after = []
accepted = 0
result = "AUDIT"
if audit_ok:
    result = "OK"
    for value in planned:
        balances_after.append(value)
    for value in known:
        used_after.append(value)
    accepted = len(seen)
else:
    for value in balances:
        balances_after.append(value)
    for value in used:
        used_after.append(value)

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("balances_after:", balances_after)
print("used_after:", used_after)
print("accepted:", accepted)
