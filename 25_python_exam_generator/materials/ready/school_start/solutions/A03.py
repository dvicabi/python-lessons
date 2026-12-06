zero = int(input())
full = int(input())
reading = int(input())
target_percent = int(input())
span = full - zero
percent = (reading - zero) * 100 / span
required_reading = zero + target_percent * span / 100
print(percent)
print(required_reading)
