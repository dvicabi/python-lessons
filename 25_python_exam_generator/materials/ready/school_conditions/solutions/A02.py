hits_a = int(input())
misses_a = int(input())
time_a = int(input())
hits_b = int(input())
misses_b = int(input())
time_b = int(input())
score_a = hits_a * 10 - misses_a * 4
score_b = hits_b * 10 - misses_b * 4
if score_a > score_b:
    winner = "A"
elif score_b > score_a:
    winner = "B"
elif time_a < time_b:
    winner = "A"
elif time_b < time_a:
    winner = "B"
else:
    winner = "TIE"
print(winner)
print(score_a, score_b)
