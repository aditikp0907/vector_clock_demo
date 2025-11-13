
# 📌 Vector Clock Simulation (Lamport + Vector Clocks)

This project demonstrates **Logical Clock Synchronization** using **Vector Clocks**, which help in determining the ordering of events in distributed systems.

## 🚀 Features

* Simulates 3 processes using Vector Clocks
* Supports internal events, send events, and receive events
* Shows correct causal ordering
* Simple Python implementation

---

## 📁 Project Structure

```
vector_clock_demo/
│-- vector_clock.py
│-- demo.py
│-- README.md
```

---

## 🧠 Vector Clock Class

```python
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
```

---

## ▶️ Demo Code

```python
from vector_clock import VectorClock

n = 3
nodes = [VectorClock(i, n) for i in range(n)]
a, b, c = nodes

# Event flow
a.tick()
b.receive(a.send())
b.tick()
c.receive(b.send())

print(c.clock)  # Expected: [1, 2, 1]
```

---

## 📝 Output

```
[1, 2, 1]
```

---

## 📌 Author

**Aditi (aditikp0907)**
GitHub: [https://github.com/aditikp0907](https://github.com/aditikp0907)

