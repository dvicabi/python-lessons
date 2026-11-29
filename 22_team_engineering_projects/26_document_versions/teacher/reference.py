users = [101, 102]
allowed = [[0, 1], [1, 2]]
user = 101
request_id = 11
used = [10]
lines = ["A", "B", "C"]
versions = [2, 1, 3]
patch = [[0, 2, "X"], [1, 1, "Y"]]

# TEAM_CODE
# 1. זיהוי
member = -1
if request_id > 0 and request_id not in used:
    for i in range(len(users)):
        if users[i] == user:
            member = i

# 2. אימות חבילה
patch_ok = len(patch) > 0
targets = []
for row in patch:
    index = row[0]
    if index < 0 or index >= len(lines) or index in targets or row[1] < 0 or len(row[2]) == 0:
        patch_ok = False
    else:
        targets.append(index)

# 3. הרשאות
permission_ok = False
if member != -1 and patch_ok:
    permission_ok = True
    permitted = allowed[member]
    for index in targets:
        if index not in permitted:
            permission_ok = False

# 4. גרסאות
version_ok = permission_ok
if permission_ok:
    for row in patch:
        if versions[row[0]] != row[1]:
            version_ok = False

# 5. תכנון
proposed_lines = []
proposed_versions = []
for value in lines:
    proposed_lines.append(value)
for value in versions:
    proposed_versions.append(value)
if version_ok:
    for row in patch:
        index = row[0]
        proposed_lines[index] = row[2]
        proposed_versions[index] += 1

# 6. התחייבות
used_after = []
for value in used:
    used_after.append(value)
lines_after = proposed_lines
versions_after = proposed_versions
changed = 0
if member == -1:
    result = "REQUEST"
elif not patch_ok:
    result = "PATCH"
elif not permission_ok:
    result = "PERMISSION"
elif not version_ok:
    result = "CONFLICT"
else:
    result = "OK"
    used_after.append(request_id)
    changed = len(targets)

# FINAL_REPORT
print("result:", result)
print("lines_after:", lines_after)
print("versions_after:", versions_after)
print("used_after:", used_after)
print("changed:", changed)
