active = [True, True, True, True, True]
points = [9, 9, 6, 6, 3]
played = [3, 2, 2, 3, 2]
met = [[False, True, False, False, False], [True, False, False, False, False], [False, False, False, True, False], [False, False, True, False, False], [False, False, False, False, False]]
court_free = [True, False, True]

# TEAM_CODE
# 01 teams
eligible = []
for i in range(len(active)):
    if active[i] and points[i] >= 0 and played[i] >= 0:
        eligible.append(i)

# 02 ranking
ranking = []
for turn in range(len(eligible)):
    best = -1
    for i in eligible:
        if i not in ranking:
            if best == -1 or points[i] > points[best] or (points[i] == points[best] and played[i] < played[best]):
                best = i
    ranking.append(best)

# 03 pairing
pairs = []
paired = []
for i in ranking:
    if i not in paired:
        rival = -1
        for j in ranking:
            if rival == -1 and j != i and j not in paired and not met[i][j]:
                rival = j
        if rival != -1:
            pairs.append([i, rival])
            paired.append(i)
            paired.append(rival)

# 04 courts
scheduled = []
waiting_pairs = []
used_courts = []
for pair in pairs:
    court = -1
    for i in range(len(court_free)):
        if court == -1 and court_free[i] and i not in used_courts:
            court = i
    if court == -1:
        waiting_pairs.append(pair)
    else:
        used_courts.append(court)
        scheduled.append([pair[0], pair[1], court])

# 05 audit
audit_ok = True
teams_seen = []
courts_seen = []
for row in scheduled:
    a = row[0]
    b = row[1]
    c = row[2]
    found = False
    for pair in pairs:
        if pair[0] == a and pair[1] == b:
            found = True
    if not found or a not in ranking or b not in ranking or a == b or a in teams_seen or b in teams_seen:
        audit_ok = False
    elif c < 0 or c >= len(court_free) or not court_free[c] or c in courts_seen or met[a][b]:
        audit_ok = False
    else:
        teams_seen.append(a)
        teams_seen.append(b)
        courts_seen.append(c)

# 06 publish
met_after = []
played_after = []
court_after = []
for line in met:
    copy = []
    for value in line:
        copy.append(value)
    met_after.append(copy)
for value in played:
    played_after.append(value)
for value in court_free:
    court_after.append(value)
result = "AUDIT"
if audit_ok:
    result = "OK"
    for row in scheduled:
        a = row[0]
        b = row[1]
        c = row[2]
        met_after[a][b] = True
        met_after[b][a] = True
        played_after[a] += 1
        played_after[b] += 1
        court_after[c] = False

# FINAL_REPORT
print("result:", result)
print("ranking:", ranking)
print("pairs:", pairs)
print("scheduled:", scheduled)
print("waiting_pairs:", waiting_pairs)
print("played_after:", played_after)
print("court_after:", court_after)
