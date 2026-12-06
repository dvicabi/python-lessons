class Notebook:
    def __init__(self, owner):
        self.owner = owner
        self.notes = []
    def add(self, text):
        self.notes.append(text)
    def count(self):
        return len(self.notes)
