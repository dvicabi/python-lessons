def leaf_paths(node, path=()):
    if isinstance(node, int):
        return [(path, node)]
    result = []
    for index, child in enumerate(node):
        result.extend(leaf_paths(child, path + (index,)))
    return result
