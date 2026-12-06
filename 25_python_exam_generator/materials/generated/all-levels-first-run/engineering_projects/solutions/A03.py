capacity = 7
arrivals = [9, 8, 4, 8, 5]
service = [6, 5, 3, 2, 4]
waiting = 0
rejected = 0
completed = []
for day in range(len(arrivals)):
    free = capacity - waiting
    accepted = arrivals[day]
    if accepted > free:
        accepted = free
    rejected = rejected + arrivals[day] - accepted
    waiting = waiting + accepted
    treated = service[day]
    if treated > waiting:
        treated = waiting
    waiting = waiting - treated
    completed.append(treated)
print(completed)
print(rejected, waiting)
