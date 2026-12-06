def build_order(deps, targets):
    state = {}
    path = []
    order = []

    def visit(name):
        if name not in deps:
            raise ValueError("unknown: " + name)
        if state.get(name, 0) == 1:
            start = path.index(name)
            raise ValueError("cycle: " + " -> ".join(path[start:] + [name]))
        if state.get(name, 0) == 0:
            state[name] = 1
            path.append(name)
            for requirement in deps[name]:
                visit(requirement)
            path.pop()
            state[name] = 2
            order.append(name)

    for target in targets:
        visit(target)
    return order
