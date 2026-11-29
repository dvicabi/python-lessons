inventory = [6, 2, 0, 0]
recipes = [[2, 0, 0, 0], [0, 1, 1, 0], [1, 0, 0, 1]]
output_item = [2, 3, 1]
yields = [1, 1, 2]
energy_cost = [2, 3, 4]
energy = 12
used = []
requests = [[11, 1, 1], [12, 0, 2], [13, 1, 1], [14, 2, 1], [15, 1, 1], [12, 0, 1]]

# TEAM_CODE
# 1. אימות בקשות
valid = []
for row in requests:
    valid.append(row[0] > 0 and row[1] >= 0 and row[1] < len(recipes) and row[2] > 0)

# 2. חישוב דרישות
needs = []
energy_need = []
for i in range(len(requests)):
    row = requests[i]
    amounts = []
    required = 0
    for j in range(len(inventory)):
        qty = 0
        if valid[i]:
            qty = recipes[row[1]][j] * row[2]
        amounts.append(qty)
    if valid[i]:
        required = energy_cost[row[1]] * row[2]
    needs.append(amounts)
    energy_need.append(required)

# 3. חישוב תוצרים
products = []
produced = []
for i in range(len(requests)):
    row = requests[i]
    item = -1
    qty = 0
    if valid[i]:
        item = output_item[row[1]]
        qty = yields[row[1]] * row[2]
    products.append(item)
    produced.append(qty)

# 4. תכנון רצף
plan = []
known = []
for value in inventory:
    plan.append(value)
for value in used:
    known.append(value)
energy_plan = energy
statuses = []
for i in range(len(requests)):
    code = requests[i][0]
    enough = True
    for j in range(len(plan)):
        if needs[i][j] > plan[j]:
            enough = False
    if not valid[i]:
        status = "INVALID"
    elif code in known:
        status = "DUPLICATE"
    elif not enough:
        status = "MATERIAL"
    elif energy_need[i] > energy_plan:
        status = "ENERGY"
    else:
        status = "OK"
        for j in range(len(plan)):
            plan[j] -= needs[i][j]
        plan[products[i]] += produced[i]
        energy_plan -= energy_need[i]
        known.append(code)
    statuses.append(status)

# 5. ביקורת רצף
check_stock = []
seen = []
for value in inventory:
    check_stock.append(value)
check_energy = energy
audit_ok = True
for i in range(len(requests)):
    if statuses[i] == "OK":
        row = requests[i]
        code = row[0]
        recipe = row[1]
        qty = row[2]
        if not valid[i] or code in used or code in seen:
            audit_ok = False
        else:
            seen.append(code)
            for j in range(len(inventory)):
                check_stock[j] -= recipes[recipe][j] * qty
                if check_stock[j] < 0:
                    audit_ok = False
            check_stock[output_item[recipe]] += yields[recipe] * qty
            check_energy -= energy_cost[recipe] * qty
            if check_energy < 0:
                audit_ok = False
for j in range(len(inventory)):
    if check_stock[j] != plan[j]:
        audit_ok = False
if check_energy != energy_plan or len(known) != len(used) + len(seen):
    audit_ok = False
for i in range(len(seen)):
    if known[len(used) + i] != seen[i]:
        audit_ok = False

# 6. עדכון
result = "AUDIT"
inventory_after = []
used_after = []
energy_after = energy
if audit_ok:
    result = "OK"
    energy_after = energy_plan
    for value in plan:
        inventory_after.append(value)
    for value in known:
        used_after.append(value)
else:
    for value in inventory:
        inventory_after.append(value)
    for value in used:
        used_after.append(value)

# FINAL_REPORT
print("result:", result)
print("statuses:", statuses)
print("inventory_after:", inventory_after)
print("energy_after:", energy_after)
print("used_after:", used_after)
