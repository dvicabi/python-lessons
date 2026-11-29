ids = [11, 12, 13, 14]
pending = [True, True, True, True]
priority = [2, 3, 1, 2]
carts = [[[0, 2], [1, 1]], [[0, 3], [0, 1]], [[2, 2]], [[1, 2], [2, 1]]]
stock = [5, 3, 3]
quota = 7

# TEAM_CODE
# 01 intake
eligible = []
for i in range(len(ids)):
    if pending[i] and priority[i] >= 0 and len(carts[i]) > 0:
        eligible.append(i)

# 02 aggregate
needs = []
valid_orders = []
for i in range(len(ids)):
    row = []
    for value in stock:
        row.append(0)
    ok = i in eligible
    if ok:
        for line in carts[i]:
            item = line[0]
            qty = line[1]
            if item < 0 or item >= len(stock) or qty <= 0:
                ok = False
            else:
                row[item] += qty
    needs.append(row)
    if ok:
        valid_orders.append(i)

# 03 ranking
units = []
for row in needs:
    total = 0
    for qty in row:
        total += qty
    units.append(total)
ranking = []
for turn in range(len(valid_orders)):
    best = -1
    for i in valid_orders:
        if i not in ranking and (best == -1 or priority[i] > priority[best]):
            best = i
    ranking.append(best)

# 04 picking
stock_plan = []
for value in stock:
    stock_plan.append(value)
quota_plan = quota
selected = []
waiting = []
for i in ranking:
    ok = units[i] <= quota_plan
    for j in range(len(stock_plan)):
        if needs[i][j] > stock_plan[j]:
            ok = False
    if ok:
        selected.append(i)
        quota_plan -= units[i]
        for j in range(len(stock_plan)):
            stock_plan[j] -= needs[i][j]
    else:
        waiting.append(i)

# 05 audit
audit_ok = True
seen = []
spent = []
for value in stock:
    spent.append(0)
used_units = 0
for i in selected:
    if i not in ranking or i in seen:
        audit_ok = False
    else:
        seen.append(i)
        used_units += units[i]
        for j in range(len(stock)):
            spent[j] += needs[i][j]
for i in waiting:
    if i not in ranking or i in seen:
        audit_ok = False
    else:
        seen.append(i)
if len(seen) != len(ranking):
    audit_ok = False
if used_units > quota or quota - used_units != quota_plan:
    audit_ok = False
for j in range(len(stock)):
    if spent[j] > stock[j] or stock[j] - spent[j] != stock_plan[j]:
        audit_ok = False

# 06 commit
pending_after = []
stock_after = []
for flag in pending:
    pending_after.append(flag)
for value in stock:
    stock_after.append(value)
quota_after = quota
result = "AUDIT"
if audit_ok:
    result = "OK"
    for i in selected:
        pending_after[i] = False
    for j in range(len(stock)):
        stock_after[j] = stock_plan[j]
    quota_after = quota_plan

# FINAL_REPORT
print("result:", result)
print("ranking:", ranking)
print("selected:", selected)
print("waiting:", waiting)
print("stock_after:", stock_after)
print("quota_after:", quota_after)
print("pending_after:", pending_after)
