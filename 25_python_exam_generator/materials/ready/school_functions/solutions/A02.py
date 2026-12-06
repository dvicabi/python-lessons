def allocate(requests, stock):
    result = []
    remaining = stock
    for request in requests:
        if request <= remaining:
            granted = request
        else:
            granted = remaining
        result.append(granted)
        remaining = remaining - granted
    return result
