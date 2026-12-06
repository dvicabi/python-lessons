class Notebook:
    def __init__(self, pages):
        self._pages = pages[:]
        self._history = []

    def pages(self):
        return self._pages[:]

    def append(self, text):
        self._history.append(self._pages[:])
        self._pages.append(text)

    def replace(self, index, text):
        if index < 0 or index >= len(self._pages):
            raise IndexError("page index")
        if self._pages[index] != text:
            self._history.append(self._pages[:])
            self._pages[index] = text

    def undo(self):
        if not self._history:
            return False
        self._pages = self._history.pop()
        return True
