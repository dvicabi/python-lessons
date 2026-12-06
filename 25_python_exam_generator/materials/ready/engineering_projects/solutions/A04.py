votes = [[1, 1, 0], [-1, 1, 1], [0, 1, 0], [1, 2, -1], [0, 1, 1], [-1, 2, 1]]
decisions = []
for row in range(len(votes)):
    valid = True
    approvals = 0
    for reviewer in range(3):
        vote = votes[row][reviewer]
        if vote != -1 and vote != 0 and vote != 1:
            valid = False
        elif vote == 1:
            approvals = approvals + 1
    if not valid:
        status = "INVALID"
    elif votes[row][0] == -1:
        status = "REJECT"
    elif approvals >= 2:
        status = "APPROVE"
    else:
        status = "REVIEW"
    decisions.append(status)
print(decisions)
