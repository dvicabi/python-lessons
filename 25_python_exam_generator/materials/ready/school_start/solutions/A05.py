tokens = int(input())
rounds = tokens // 5
first_team = 2 * rounds
second_team = 3 * rounds
leftover = tokens - first_team - second_team
print(first_team, second_team, leftover)
