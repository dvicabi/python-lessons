artists = [1, 1, 2, 3, 2]
durations = [4, 3, 5, 2, 3]
scores = [9, 9, 8, 6, 7]
enabled = [True, True, True, True, True]
played = [4]
last_artist = 1
budget = 9
limit = 3

# TEAM_CODE
# 1. סינון
eligible = []
for i in range(len(artists)):
    if enabled[i] and durations[i] > 0 and scores[i] >= 0 and i not in played:
        eligible.append(i)

# 2. דירוג
ranking = []
for turn in range(len(eligible)):
    best = -1
    for i in eligible:
        if i not in ranking:
            if best == -1 or scores[i] > scores[best] or (scores[i] == scores[best] and durations[i] < durations[best]):
                best = i
    ranking.append(best)

# 3. בחירת רצף
selected = []
time_plan = budget
artist_plan = last_artist
for turn in range(limit):
    best = -1
    for i in ranking:
        if best == -1 and i not in selected and durations[i] <= time_plan and artists[i] != artist_plan:
            best = i
    if best != -1:
        selected.append(best)
        time_plan -= durations[best]
        artist_plan = artists[best]

# 4. בדיקת סדר
audit_ok = True
seen = []
previous = last_artist
spent = 0
for i in selected:
    if i not in eligible or i in seen:
        audit_ok = False
    else:
        if artists[i] == previous:
            audit_ok = False
        previous = artists[i]
        seen.append(i)
        spent += durations[i]

# 5. בדיקת תקציב והיסטוריה
if spent > budget or budget - spent != time_plan or previous != artist_plan or len(selected) > limit:
    audit_ok = False
history_plan = []
for value in played:
    history_plan.append(value)
for i in seen:
    history_plan.append(i)

# 6. עדכון
result = "AUDIT"
minutes_after = budget
last_artist_after = last_artist
played_after = []
if audit_ok:
    result = "OK"
    minutes_after = time_plan
    last_artist_after = artist_plan
    for i in history_plan:
        played_after.append(i)
else:
    for i in played:
        played_after.append(i)

# FINAL_REPORT
print("result:", result)
print("selected:", selected)
print("minutes_after:", minutes_after)
print("played_after:", played_after)
print("last_artist_after:", last_artist_after)
