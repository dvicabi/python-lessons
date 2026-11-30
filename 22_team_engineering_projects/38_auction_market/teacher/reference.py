inventory = [3, 2]
reserve = [3, 4]
balances = [20, 15, 6]
used = [90]
bids = [[91, 0, 0, 2, 5], [92, 1, 0, 2, 6], [93, 0, 1, 2, 5], [94, 2, 1, 1, 5], [95, 1, 1, 1, 3], [92, 2, 0, 1, 8], [96, 0, 0, 1, 4]]

# TEAM_CODE
# 1. אימות
valid = []
for row in bids:
    valid.append(row[0] > 0 and row[1] >= 0 and row[1] < len(balances) and row[2] >= 0 and row[2] < len(inventory) and row[3] > 0 and row[4] > 0)

# 2. סינון
seen_batch = []
eligible = []
statuses = []
for i in range(len(bids)):
    row = bids[i]
    code = row[0]
    if not valid[i]:
        statuses.append("INVALID")
    elif code in used or code in seen_batch:
        statuses.append("DUPLICATE")
    else:
        seen_batch.append(code)
        if row[4] < reserve[row[2]]:
            statuses.append("RESERVE")
        else:
            statuses.append("READY")
            eligible.append(i)

# 3. דירוג
ranking = []
for turn in range(len(eligible)):
    best = -1
    for i in eligible:
        if i not in ranking and (best == -1 or bids[i][4] > bids[best][4]):
            best = i
    ranking.append(best)

# 4. הקצאה
stock_plan = []
balance_plan = []
known = []
for qty in inventory:
    stock_plan.append(qty)
for value in balances:
    balance_plan.append(value)
for code in used:
    known.append(code)
revenue = 0
for i in ranking:
    row = bids[i]
    buyer = row[1]
    item = row[2]
    qty = row[3]
    total = qty * row[4]
    if qty > stock_plan[item]:
        statuses[i] = "STOCK"
    elif total > balance_plan[buyer]:
        statuses[i] = "FUNDS"
    else:
        statuses[i] = "WON"
        stock_plan[item] -= qty
        balance_plan[buyer] -= total
        known.append(row[0])
        revenue += total

# 5. ביקורת
audit_ok = True
stock_check = []
balance_check = []
winners = []
total_check = 0
for qty in inventory:
    stock_check.append(qty)
for value in balances:
    balance_check.append(value)
for i in ranking:
    row = bids[i]
    code = row[0]
    if statuses[i] == "WON":
        if i not in eligible or code in used or code in winners:
            audit_ok = False
        else:
            buyer = row[1]
            item = row[2]
            qty = row[3]
            total = qty * row[4]
            winners.append(code)
            stock_check[item] -= qty
            balance_check[buyer] -= total
            total_check += total
            if stock_check[item] < 0 or balance_check[buyer] < 0:
                audit_ok = False
for i in range(len(inventory)):
    if stock_check[i] != stock_plan[i]:
        audit_ok = False
for i in range(len(balances)):
    if balance_check[i] != balance_plan[i]:
        audit_ok = False
if total_check != revenue or len(known) != len(used) + len(winners):
    audit_ok = False
for i in range(len(winners)):
    if known[len(used) + i] != winners[i]:
        audit_ok = False

# 6. עדכון
result = "AUDIT"
inventory_after = []
balances_after = []
used_after = []
if audit_ok:
    result = "OK"
    inventory_after = stock_plan
    balances_after = balance_plan
    used_after = known
else:
    for value in inventory:
        inventory_after.append(value)
    for value in balances:
        balances_after.append(value)
    for code in used:
        used_after.append(code)
    revenue = 0

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("ranking:", ranking)
print("inventory_after:", inventory_after)
print("balances_after:", balances_after)
print("used_after:", used_after)
print("revenue:", revenue)
