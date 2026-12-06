def peak_load(intervals):
    changes = {}
    for start, stop, weight in intervals:
        changes[start] = changes.get(start, 0) + weight
        changes[stop] = changes.get(stop, 0) - weight
    times = sorted(changes)
    load = 0
    peak = 0
    spans = []
    for index in range(len(times) - 1):
        start = times[index]
        stop = times[index + 1]
        load += changes[start]
        if load > peak:
            peak = load
            spans = [(start, stop)]
        elif load == peak and peak > 0:
            if spans and spans[-1][1] == start:
                spans[-1] = (spans[-1][0], stop)
            else:
                spans.append((start, stop))
    return peak, spans
