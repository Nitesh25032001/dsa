# dynamic array
class DynamicArray:
    def __init__(self):
        self.capacity = 4
        self.size = 0
        self.array = [None] * self.capacity

    def resize(self, new_capacity):
        new_array = [None] * new_capacity
        for i in range(self.size):
            new_array[i] = self.array[i]
        self.array = new_array
        self.capacity = new_capacity

    def append(self, value):
        if self.size == self.capacity:
            self.resize(self.capacity * 2)

        self.array[self.size] = value
        self.size += 1

    def insert(self, index, value):
        if index < 0 or index > self.size:
            print("Index out of bounds")
            return

        if self.size == self.capacity:
            self.resize(self.capacity * 2)

        for i in range(self.size, index, -1):
            self.array[i] = self.array[i-1]

        self.array[index] = value
        self.size += 1

    def pop(self):
        if self.size == 0:
            print("Array is empty")
            return

        value = self.array[self.size - 1]
        self.size -= 1
        return value

    def display(self):
        print(self.array[:self.size])
arr = DynamicArray()

for i in range(10):
    arr.append(i)

arr.insert(2, 99)
arr.display()
arr.pop()
arr.display()