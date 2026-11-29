recipients = [10, 20]
free = [5, 4]
stored = [[90, 0, 2]]
confirmed = [90]
requests = [[91, 10, 3, 0], [92, 20, 4, 1], [91, 10, 3, 1], [93, 10, 3, 1], [91, 20, 3, 1], [94, 10, 2, 1]]

# TEAM_CODE
# 1. אימות
valid = []
for row in requests:
    valid.append(row[0] > 0 and row[2] > 0 and (row[3] == 0 or row[3] == 1))

# 2. מיפוי נמענים
indexes = []
for row in requests:
    found = -1
    for i in range(len(recipients)):
        if row[1] == recipients[i]:
            found = i
    indexes.append(found)

# 3. תכנון מסירה
free_plan = []
store_plan = []
for qty in free:
    free_plan.append(qty)
for row in stored:
    store_plan.append([row[0], row[1], row[2]])
delivery = []
for i in range(len(requests)):
    row = requests[i]
    j = indexes[i]
    found = -1
    for k in range(len(store_plan)):
        if store_plan[k][0] == row[0]:
            found = k
    if not valid[i]:
        status = "INVALID"
    elif j == -1:
        status = "UNKNOWN"
    elif found != -1:
        if store_plan[found][1] == j and store_plan[found][2] == row[2]:
            status = "ALREADY"
        else:
            status = "CONFLICT"
    elif free_plan[j] < row[2]:
        status = "FULL"
    else:
        status = "STORED"
        free_plan[j] -= row[2]
        store_plan.append([row[0], j, row[2]])
    delivery.append(status)

# 4. אישורי קבלה
ack_plan = []
for code in confirmed:
    ack_plan.append(code)
statuses = []
for i in range(len(requests)):
    code = requests[i][0]
    status = delivery[i]
    if status == "STORED" or status == "ALREADY":
        if code in ack_plan:
            status = "ACKED"
        elif requests[i][3] == 1:
            ack_plan.append(code)
            status = "ACKED"
        else:
            status = "WAIT_ACK"
    statuses.append(status)

# 5. ביקורת
seen = []
spent = []
audit_ok = True
for qty in free:
    spent.append(0)
for i in range(len(store_plan)):
    row = store_plan[i]
    code = row[0]
    j = row[1]
    if code in seen or j < 0 or j >= len(free) or row[2] <= 0:
        audit_ok = False
    else:
        seen.append(code)
        if i >= len(stored):
            spent[j] += row[2]
for j in range(len(free)):
    if free_plan[j] < 0 or free[j] - spent[j] != free_plan[j]:
        audit_ok = False
seen_ack = []
for code in ack_plan:
    if code not in seen or code in seen_ack:
        audit_ok = False
    seen_ack.append(code)

# 6. התחייבות
result = "AUDIT"
free_after = []
stored_after = []
confirmed_after = []
if audit_ok:
    result = "OK"
    for qty in free_plan:
        free_after.append(qty)
    for row in store_plan:
        stored_after.append([row[0], row[1], row[2]])
    for code in ack_plan:
        confirmed_after.append(code)
else:
    for qty in free:
        free_after.append(qty)
    for row in stored:
        stored_after.append([row[0], row[1], row[2]])
    for code in confirmed:
        confirmed_after.append(code)

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("free_after:", free_after)
print("stored_after:", stored_after)
print("confirmed_after:", confirmed_after)
