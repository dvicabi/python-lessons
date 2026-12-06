temperature = 66
battery = 37
if temperature >= 75:
    status = "STOP"
elif battery < 20:
    status = "CHARGE"
else:
    status = "RUN"
print(status)
