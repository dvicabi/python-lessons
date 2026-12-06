class Printer:
    def __init__(self, rate, queued_pages, ready):
        self.rate = rate
        self.queued_pages = queued_pages
        self.ready = ready
    def finish_minutes(self, pages):
        return (self.queued_pages + pages + self.rate - 1) // self.rate

def choose_printer(printers, pages):
    best_index = -1
    best_minutes = 0
    for index in range(len(printers)):
        printer = printers[index]
        if printer.ready:
            minutes = printer.finish_minutes(pages)
            if best_index == -1 or minutes < best_minutes:
                best_index = index
                best_minutes = minutes
    return best_index
