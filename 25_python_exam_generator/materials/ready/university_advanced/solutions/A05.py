class TemporaryOverride:
    def __init__(self, mapping, updates):
        self.mapping = mapping
        self.updates = dict(updates)
        self.active = False
        self.missing = object()

    def __enter__(self):
        if self.active:
            raise RuntimeError("already active")
        self.before = {}
        for key in self.updates:
            self.before[key] = self.mapping.get(key, self.missing)
        self.mapping.update(self.updates)
        self.active = True
        return self.mapping

    def __exit__(self, error_type, error, traceback):
        for key, previous in self.before.items():
            if previous is self.missing:
                self.mapping.pop(key, None)
            else:
                self.mapping[key] = previous
        self.active = False
        return False
