level = int(input())
if level < 0 or level > 100:
    print("INVALID")
elif level >= 80:
    print("ALERT")
else:
    print("NORMAL")
