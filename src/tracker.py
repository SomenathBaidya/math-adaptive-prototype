class Tracker:
    def __init__(self):
        self.total = 0
        self.correct = 0

    def update(self, is_correct):
        self.total += 1
        if is_correct:
            self.correct += 1

    def accuracy(self):
        if self.total == 0:
            return 0
        return self.correct / self.total
