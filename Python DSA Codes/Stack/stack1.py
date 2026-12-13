
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Stack:
    def __init__(self):
        self.top = None

    def isEmpty(self):
        return self.top is None

    def push(self):
        n = int(input("How many elements you want to push: "))

        for i in range(1, n + 1):
            data = int(input(f"Enter element {i}: "))

            value = Node(data)

            value.next = self.top
            self.top = value

    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            temp = self.top
            print("Popped element:", temp.data)
            self.top = self.top.next
        return temp

    def peek(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print("Top element:", self.top.data)
            
    def reversed(self):
        while self.pop() is not self.isEmpty():
            temp = self.pop()
            temp.next = self.top
            self.top = temp
        
        

    def display(self):
        if self.isEmpty():
            print("Stack is Empty")
            return

        temp = self.top

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


obj = Stack()

obj.push()
obj.reversed()
obj.display()

