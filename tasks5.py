from collections import deque

q = deque()
q.append(10)     # enqueue (O(1))
x = q.popleft()  # dequeue (O(1))
