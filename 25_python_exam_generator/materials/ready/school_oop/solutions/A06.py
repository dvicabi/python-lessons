class Task:
    def __init__(self, name, prerequisites):
        self.name = name
        self.prerequisites = prerequisites[:]
    def can_start(self, completed, now):
        ready = self.name not in completed
        for name in self.prerequisites:
            if name not in completed:
                ready = False
        return ready

class DelayedTask(Task):
    def __init__(self, name, prerequisites, not_before):
        super().__init__(name, prerequisites)
        self.not_before = not_before
    def can_start(self, completed, now):
        return super().can_start(completed, now) and now >= self.not_before

def ready_names(tasks, completed, now):
    result = []
    for task in tasks:
        if task.can_start(completed, now):
            result.append(task.name)
    return result
