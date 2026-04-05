# Circular queue code
class circular_queue:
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

    def display(self):
        if self.size == 0:
            print("empty")
            return
        i = self.front
        for _ in range(self.size):
            print(self.q[i], end=" ")
            i = (i + 1) % self.cap
        print()

cq = circular_queue(3)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.display()
cq.dequeue()
cq.display()