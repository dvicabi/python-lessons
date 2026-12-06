start_hour = 20
start_minute = 17
duration = 111
total = start_hour * 60 + start_minute + duration
elapsed_days = total // 1440
remaining = total % 1440
hour = remaining // 60
minute = remaining % 60
print(elapsed_days, hour, minute)
