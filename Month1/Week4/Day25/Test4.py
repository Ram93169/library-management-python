# Circular Queue (simulation)
# Using your circular queue class:
# Task A - Add a peek() method
# → should return front element without removing it
class circular_Q:
    def __init__(self, k):
        self.q = [None] * k
        self.cap = k
        self.front = 0
        self.rear = -1
        self.size = 0

    def enqueue(self, x):
        if self.size == self.cap:
            print("Full")
            return
        self.rear = (self.rear + 1) % self.cap
        self.q[self.rear] = x
        self.size+=1

    def dequeue(self):
        if self.size == 0:
            print("Empty")
            return
        val = self.q[self.front]
        self.front = (self.front + 1) % self.cap
        self.size-=1
        return val

    def peek(self):
        if self.size == 0:
            print("Empty")
            return
        val = self.q[self.front]
        return val

    def display(self):
        if self.size == 0:
            print("Empty")
            return
        i = self.front
        for _ in range(self.size):
            print(self.q[i], end=" ")
            i = (i + 1) % self.cap
        print()

cq = circular_Q(4)
cq.enqueue(1)
cq.enqueue(2)
cq.dequeue()
cq.enqueue(3)
cq.enqueue(4)
cq.enqueue(5)
cq.display()
print(cq.front)