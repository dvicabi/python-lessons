def count_schedules(counts):
    memo = {}

    def solve(remaining, last):
        key = (remaining, last)
        if key in memo:
            return memo[key]
        if sum(remaining) == 0:
            return 1
        total = 0
        for kind in range(len(remaining)):
            if kind != last and remaining[kind] > 0:
                next_counts = remaining[:kind] + (remaining[kind] - 1,) + remaining[kind + 1:]
                total += solve(next_counts, kind)
        memo[key] = total
        return total

    return solve(counts, -1)
