def apply_events(events):
    seen = {}
    balances = {}
    conflicts = []
    conflict_ids = set()
    for event_id, account, delta in events:
        payload = (account, delta)
        if event_id not in seen:
            seen[event_id] = payload
            balances[account] = balances.get(account, 0) + delta
        elif seen[event_id] != payload and event_id not in conflict_ids:
            conflicts.append(event_id)
            conflict_ids.add(event_id)
    return balances, conflicts
