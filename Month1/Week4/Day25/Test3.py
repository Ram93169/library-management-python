# Queue using deque
# Using collections.deque, implement a queue with:
from collections import deque
dq = deque()
dq.append(10)
dq.append(20)
print(dq.popleft())
print(dq[0])