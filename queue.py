#queue
class Queue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    def enqueue(self, item):
        if (self.rear + 1) % self.capacity == self.front:
            print("Queue Overflow")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = item

    def dequeue(self):
        if self.front == -1:
            print("Queue Underflow")
            return None

        item = self.queue[self.front]

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        return item

    def size(self):
        if self.front == -1:
            return 0
        return (self.rear - self.front + self.capacity) % self.capacity + 1
q = Queue(5)

for i in range(5):
    q.enqueue(i)

print("Queue size:", q.size())

q.dequeue()
q.dequeue()

print("Queue size after dequeues:", q.size())
