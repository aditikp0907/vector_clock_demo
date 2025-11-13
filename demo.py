from vector_clock import VectorClock

n = 3
nodes = [VectorClock(i, n) for i in range(n)]
a, b, c = nodes

# Event flow
a.tick()                 # a internal event
b.receive(a.send())      # b receives from a
b.tick()                 # b internal event
c.receive(b.send())      # c receives from b

print(c.clock)  # Expected: [1, 2, 1]
