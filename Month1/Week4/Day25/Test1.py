# A queue follows FIFO (First In, First Out). deque supports O(1) enqueue/dequeue.
# Queue using collections.deque
# Enqueue → append(x)
# Dequeue → popleft()
# Peek → q[0]
# Empty check → not q
from collections import deque

q = deque()
q.append(10)
q.append(20)
q.append(30)
print(q.popleft())
print(q[0])
print(q)
print(q.pop())
print(q)
