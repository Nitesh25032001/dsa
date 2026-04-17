class StaticArray:
    def __init__(self,capacity):
        self.capacity = capacity
        self.size = 0
        self.array = [None]*capacity
        
    def append(self,value):
        if self.size == self.capacity:
            print("array is full")
            return
        self.array[self.size] = value
        self.size += 1
    
    def insert(self,index,value):
        if index < 0 or index > self.size:
            print("index out of bounds")
            return
        if self.size == self.capacity:
            print("array is full")
            return
        for i in range(self.size,index,-1):
            self.array[i] = self.array[i-1]
            
            self.array[index]= value
            self.size += 1
    
    def display(self):
        print(self.array[:self.size])
arr = StaticArray(5)

for i in range(6):
    arr.append(i)
    arr.display()       