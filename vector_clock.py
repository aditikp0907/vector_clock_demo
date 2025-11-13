class VectorClock:
    def __init__(self, pid, n):
        self.pid = pid
        self.clock = [0] * n

    def tick(self):
        self.clock[self.pid] += 1

    def send(self):
        self.tick()
        return self.clock[:]

    def receive(self, incoming):
        self.tick()
        for i in range(len(self.clock)):
            self.clock[i] = max(self.clock[i], incoming[i])
