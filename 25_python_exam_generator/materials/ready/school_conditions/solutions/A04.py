has_reservation = input()
has_id = input()
seats = int(input())
if has_id == "no":
    print("DENIED")
elif has_reservation == "yes":
    print("RESERVED")
elif seats > 0:
    print("WALK_IN")
else:
    print("WAIT")
