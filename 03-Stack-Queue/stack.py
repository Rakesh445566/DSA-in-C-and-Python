# Stack using List - DSA Practice

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)
        print(f"{item} pushed")

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return "Stack is Empty!"

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return "Stack is Empty!"

    def is_empty(self):
        return len(self.stack) == 0

    def display(self):
        print("Stack:", self.stack)

# Testing
s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.display()
print("Popped:", s.pop())
print("Top:", s.peek())
s.display()
