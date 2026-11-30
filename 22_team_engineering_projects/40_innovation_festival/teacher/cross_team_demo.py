"""Optional cross-team capstone, using the actual project 40 reference."""
from pathlib import Path

reference = (Path(__file__).resolve().parent / "reference.py").read_text(encoding="utf-8")
base, code = reference.split("# TEAM_CODE\n", 1)
code = code.split("# FINAL_REPORT\n", 1)[0]
ns = {}
exec(base, ns)
exec(code, ns)
assert ns["result"] == "OK"

# Publish the committed plan, rather than a hardcoded copy.
selected = ns["selected"]
sizes = ns["sizes"]
offers = []
for i in range(len(selected)):
    if selected[i][0] != -1:
        offers.append([i, selected[i][0], selected[i][1], sizes[i]])
assert offers == [[0, 1, 0, 4], [1, 0, 0, 3]]
print("offers:", offers)

remaining_seats = []
registration_ids = []
for offer in offers:
    remaining_seats.append(offer[3])

requests = [[101, 0, 3], [102, 2, 1], [103, 0, 2], [101, 1, 1], [104, 1, 3]]
registration_status = []
for row in requests:
    found = -1
    for i in range(len(offers)):
        if offers[i][0] == row[1]:
            found = i
    if row[0] <= 0 or row[2] <= 0:
        status = "INVALID"
    elif found == -1:
        status = "UNKNOWN"
    elif row[0] in registration_ids:
        status = "DUPLICATE"
    elif row[2] > remaining_seats[found]:
        status = "FULL"
    else:
        status = "OK"
        remaining_seats[found] -= row[2]
        registration_ids.append(row[0])
    registration_status.append(status)
assert registration_status == ["OK", "UNKNOWN", "FULL", "DUPLICATE", "OK"]
assert remaining_seats == [1, 0]
assert registration_ids == [101, 104]
print(registration_status, remaining_seats, registration_ids)
# Second batch reads the remaining capacity, rather than resetting it.
requests = [[105, 0, 1]]
for row in requests:
    found = -1
    for i in range(len(offers)):
        if offers[i][0] == row[1]:
            found = i
    if row[0] > 0 and row[2] > 0 and found != -1 and row[0] not in registration_ids and row[2] <= remaining_seats[found]:
        remaining_seats[found] -= row[2]
        registration_ids.append(row[0])
assert remaining_seats == [0, 0]
assert registration_ids == [101, 104, 105]
print("PASS: cross-team handoff and second registration")
