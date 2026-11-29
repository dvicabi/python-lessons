ids = [101, 102, 103, 104]
kinds = [0, 0, 1, 1]
needs = [3, 2, 4, 1]
urgency = [3, 1, 2, 3]
wait = [0, 5, 1, 1]
stock = [3, 3]
quota = 5

# TEAM_CODE
# 01 intake
eligible = []
for i in range(len(ids)):
    if kinds[i] >= 0 and kinds[i] < len(stock) and needs[i] > 0 and urgency[i] >= 1 and urgency[i] <= 3 and wait[i] >= 0:
        eligible.append(i)

# 02 ranking
ranking = []
for turn in range(len(eligible)):
    best = -1
    for i in eligible:
        if i not in ranking:
            if best == -1 or urgency[i] > urgency[best] or (urgency[i] == urgency[best] and wait[i] > wait[best]):
                best = i
    ranking.append(best)

# 03 stock_check
stock_candidates = []
for i in ranking:
    if stock[kinds[i]] > 0:
        stock_candidates.append(i)

# 04 allocation
grants = []
stock_plan = []
for value in needs:
    grants.append(0)
for value in stock:
    stock_plan.append(value)
quota_plan = quota
for turn in range(quota):
    for i in stock_candidates:
        kind = kinds[i]
        if grants[i] < needs[i] and stock_plan[kind] > 0 and quota_plan > 0:
            grants[i] += 1
            stock_plan[kind] -= 1
            quota_plan -= 1

# 05 audit
audit_ok = True
spent = []
for value in stock:
    spent.append(0)
total = 0
for i in range(len(grants)):
    if grants[i] < 0 or grants[i] > needs[i]:
        audit_ok = False
    elif grants[i] > 0:
        if i not in stock_candidates:
            audit_ok = False
        else:
            spent[kinds[i]] += grants[i]
            total += grants[i]
if total > quota or quota - total != quota_plan:
    audit_ok = False
for j in range(len(stock)):
    if spent[j] > stock[j] or stock[j] - spent[j] != stock_plan[j]:
        audit_ok = False

# 06 commit
needs_after = []
stock_after = []
for value in needs:
    needs_after.append(value)
for value in stock:
    stock_after.append(value)
quota_after = quota
result = "AUDIT"
if audit_ok:
    result = "OK"
    for i in range(len(needs)):
        needs_after[i] -= grants[i]
    for j in range(len(stock)):
        stock_after[j] = stock_plan[j]
    quota_after = quota_plan

# FINAL_REPORT
print("result:", result)
print("ranking:", ranking)
print("grants:", grants)
print("needs_after:", needs_after)
print("stock_after:", stock_after)
print("quota_after:", quota_after)
