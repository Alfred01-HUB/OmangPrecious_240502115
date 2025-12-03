class QueueNode:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedQueue:
        def __init__(self):
            self.front = None
            self.rear = None

        def enqueue(self, value):
            node = QueueNode(value)

            if self.rear is None:
                self.front = node
                self.rear = node
                return

            self.rear.next = node
            self.rear = node

        def dequeue(self):
            if self.front is None:
                raise IndexError("Queue is empty")

            value = self.front.value
            self.front = self.front.next

            if self.front is None:
                self.rear = None

            return value

        def is_empty(self):
            return self.front is None

        def peek(self):
            if self.front is None:
                raise IndexError("Queue is empty")
            return self.front.value
