class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = self.tail = new_node
            return new_node

        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node
        return new_node

    def insert_before(self, target, data):
        new_node = Node(data)

        if target == self.head:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
            return new_node

        new_node.next = target
        new_node.prev = target.prev
        target.prev.next = new_node
        target.prev = new_node
        return new_node

    def delete_node(self, key):
        curr = self.head

        while curr:
            if curr.data == key:
                if curr.prev:
                    curr.prev.next = curr.next
                else:
                    self.head = curr.next

                if curr.next:
                    curr.next.prev = curr.prev
                else:
                    self.tail = curr.prev
                return True
            curr = curr.next
        return False

    def print_forward(self):
        curr = self.head
        while curr:
            print(curr.data, end=" <-> ")
            curr = curr.next
        print("None")
dll = DoublyLinkedList()

nodes = []
for i in range(4):
    nodes.append(dll.insert_end(i))

dll.print_forward()
node2 = nodes[2]
dll.insert_before(node2, 10)
dll.print_forward()