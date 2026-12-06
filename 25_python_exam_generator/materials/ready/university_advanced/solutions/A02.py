class WindowSeries:
    def __init__(self, values, width):
        if width < 1:
            raise ValueError("width must be positive")
        self._values = list(values)
        self._width = width

    def __iter__(self):
        for index in range(len(self._values) - self._width + 1):
            yield tuple(self._values[index:index + self._width])
