class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_front(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        curr = self.head
        while curr.next:
            curr = curr.next

        curr.next = new_node

    def insert_before(self, target, data):
        if self.head is None:
            return

        new_node = Node(data)

        if self.head == target:
            new_node.next = self.head
            self.head = new_node
            return

        curr = self.head
        while curr.next != target:
            curr = curr.next

        new_node.next = target
        curr.next = new_node

    def delete_front(self):
        if self.head:
            self.head = self.head.next

    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")
sll = SinglyLinkedList()

for i in range(4):
    sll.insert_end(i)

sll.print_list()
node2 = sll.head.next.next
sll.insert_before(node2, 10)
sll.print_list()