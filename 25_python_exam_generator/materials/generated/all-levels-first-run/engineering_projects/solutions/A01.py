manager = False
tutor = False
coordinator = False
allowed = (manager and not tutor and not coordinator) or (tutor and not manager and not coordinator) or (coordinator and not manager and not tutor)
print(allowed)
