class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularQueue:
    def __init__(self):
        self.tail = None

    def enqueue(self, data):
        new_node = Node(data)

        if self.tail is None:
            self.tail = new_node
            new_node.next = new_node
        else:
            new_node.next = self.tail.next
            self.tail.next = new_node
            self.tail = new_node

    def dequeue(self):
        if self.tail is None:
            print("Queue is empty")
            return

        if self.tail.next == self.tail:
            self.tail = None
        else:
            self.tail.next = self.tail.next.next

    def is_empty(self):
        return self.tail is None

    def print_queue(self):
        if self.tail is None:
            print("Empty")
            return

        curr = self.tail.next
        while True:
            print(curr.data, end=" ")
            curr = curr.next
            if curr == self.tail.next:
                break
        print()
cq = CircularQueue()

for i in range(10):
    cq.enqueue(i)

print("Queue enqueued 0-9")

for _ in range(5):
    cq.dequeue()

print("Dequeued 5, remaining:")
cq.print_queue()